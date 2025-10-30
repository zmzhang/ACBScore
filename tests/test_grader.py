"""
Tests for grader module.
"""

import unittest
from unittest.mock import patch, MagicMock
from src.grader import ChemistryGrader

class TestChemistryGrader(unittest.TestCase):
    @patch('src.grader.ChatOpenAI')
    def test_grading_success(self, mock_chat):
        # Mock the LLM
        mock_llm = MagicMock()
        mock_response = MagicMock()
        mock_response.content = '''{
  "score": 85,
  "deductions": ["-10: Incorrect units", "-5: Missing significant figures"],
  "analysis": "Good attempt but needs work on units.",
  "suggestions": ["Check units carefully", "Use proper sig figs"]
}'''
        mock_llm.return_value = mock_response
        mock_chat.return_value = mock_llm
        
        grader = ChemistryGrader('ref.jpg', 'stu.jpg')
        score, deductions, analysis, suggestions = grader.grade()
        
        self.assertEqual(score, 85)
        self.assertIn("-10: Incorrect units", deductions)
        self.assertEqual(analysis, "Good attempt but needs work on units.")
        self.assertIn("Check units carefully", suggestions)

    @patch('src.grader.ChatOpenAI')
    def test_grading_error(self, mock_chat):
        mock_chat.side_effect = Exception("API Error")
        
        grader = ChemistryGrader('ref.jpg', 'stu.jpg')
        score, deductions, analysis, suggestions = grader.grade()
        
        self.assertEqual(score, 0)
        self.assertIn("Grading error", analysis)

if __name__ == "__main__":
    unittest.main()