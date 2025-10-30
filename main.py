#!/usr/bin/env python3
"""
Main entry point for the Chemistry Grader Agent.
"""

from src.grader import ChemistryGrader

def main():
    print("Analytical Chemistry Assignment Grader")
    print("=====================================")

    # For demo, hardcode
    reference = "The concentration is 0.1 M."
    student = input("Enter student answer: ")

    grader = ChemistryGrader(reference)
    score, deductions, analysis, suggestions = grader.grade(student)

    print(f"Score: {score}/100")
    print("Deductions:")
    for ded in deductions:
        print(f"  {ded}")
    print(f"Analysis: {analysis}")
    print("Suggestions:")
    for sug in suggestions:
        print(f"  {sug}")

if __name__ == "__main__":
    main()