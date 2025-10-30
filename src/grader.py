"""
Grader module for analytical chemistry assignments.
"""

import os
import json
import base64
from langchain_openai import ChatOpenAI
from langchain_core.messages import HumanMessage
from PIL import Image
import io

class ChemistryGrader:
    def __init__(self, reference_image_path, student_image_path):
        self.reference_image_path = reference_image_path
        self.student_image_path = student_image_path
        api_key = os.getenv('OPENROUTER_API_KEY')
        if not api_key:
            raise ValueError("OPENROUTER_API_KEY environment variable not set")
        self.llm = ChatOpenAI(
            model="openai/gpt-4o",
            openai_api_key=api_key,
            openai_api_base="https://openrouter.ai/api/v1"
        )

    def _image_to_base64(self, image_path):
        with Image.open(image_path) as img:
            # Convert to RGB if necessary
            if img.mode != 'RGB':
                img = img.convert('RGB')
            buffer = io.BytesIO()
            img.save(buffer, format='JPEG')
            return base64.b64encode(buffer.getvalue()).decode('utf-8')

    def grade(self):
        """
        Grade the student answer image against the reference image using LLM.
        Returns score (0-100), deductions list, analysis, suggestions.
        """
        try:
            ref_b64 = self._image_to_base64(self.reference_image_path)
            stu_b64 = self._image_to_base64(self.student_image_path)
        except Exception as e:
            return 0, ["-100: Error processing images"], f"Error: {str(e)}", ["Ensure images are valid JPEG/PNG files"]

        prompt = """
You are an expert analytical chemistry professor grading student assignments.

Analyze the provided images:
- Image 1: The reference answer
- Image 2: The student's submission

Grade the student's work out of 100 points based on accuracy, completeness, proper use of units, significant figures, analytical techniques, and chemistry concepts.

Provide your response in the following JSON format:
{
  "score": <integer 0-100>,
  "deductions": ["-X: reason", "-Y: reason", ...],
  "analysis": "Detailed analysis text",
  "suggestions": ["Suggestion 1", "Suggestion 2", ...]
}

Be specific in deductions and constructive in suggestions.
"""

        content = [
            {"type": "text", "text": prompt},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{ref_b64}"}},
            {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{stu_b64}"}}
        ]

        message = HumanMessage(content=content)

        try:
            response = self.llm.invoke([message])
            response_text = response.content.strip()
            # Remove markdown if present
            if response_text.startswith('```json'):
                response_text = response_text[7:]
            if response_text.endswith('```'):
                response_text = response_text[:-3]
            result = json.loads(response_text)
            score = result.get('score', 0)
            deductions = result.get('deductions', [])
            analysis = result.get('analysis', 'No analysis provided')
            suggestions = result.get('suggestions', [])
            return score, deductions, analysis, suggestions
        except json.JSONDecodeError:
            return 0, ["-100: Failed to parse grading response"], f"LLM Response: {response_text}", ["Contact administrator for grading issues"]
        except Exception as e:
            return 0, ["-100: Grading error"], f"Error: {str(e)}", ["Try again or check API key"]