from ai.granite import ask_granite


def generate_learning_roadmap(evaluation):

    prompt = f"""
You are an expert career mentor.

Based on this interview evaluation:

{evaluation}

Create a personalized learning roadmap.

Requirements:

## Skills to Improve
- Give exactly 5 skills.

## 30-Day Learning Plan

Week 1
- Day 1
- Day 2
- Day 3
- Day 4
- Day 5
- Day 6
- Day 7

Week 2
- Day 8
- Day 9
- Day 10
- Day 11
- Day 12
- Day 13
- Day 14

Week 3
- Day 15
- Day 16
- Day 17
- Day 18
- Day 19
- Day 20
- Day 21

Week 4
- Day 22
- Day 23
- Day 24
- Day 25
- Day 26
- Day 27
- Day 28
- Day 29
- Day 30

## Practice Projects
Give exactly 3 projects.

## Free Learning Resources
Recommend YouTube channels and official documentation.

## Interview Tips
Give exactly 5 interview tips.

IMPORTANT:
- Return the COMPLETE roadmap.
- Do NOT skip any week.
- Do NOT stop before Day 30.
"""

    return ask_granite(prompt)
