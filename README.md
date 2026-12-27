<div align="center">

# India Quiz Game

**A file-driven multiple-choice quiz with elapsed-time scoring.**

![Python](https://img.shields.io/badge/Python-CLI-3776AB?style=flat-square&logo=python&logoColor=white) ![Status](https://img.shields.io/badge/Project-Learning%20exercise-64748b?style=flat-square)

</div>

## What it demonstrates

- Reading and parsing a pipe-delimited question bank.
- Presenting four options and comparing an answer.
- Measuring elapsed response time with Python's `time` module.
- Tracking score and replaying a session.

## Run locally

Clone the repository. The current script expects the question bank inside a folder called `Quiz Game`, so prepare that folder without modifying source code.

```bash
git clone https://github.com/Kshitij2011-spec/Quiz-game.git
cd Quiz-game
python -c "from pathlib import Path; import shutil; Path('Quiz Game').mkdir(exist_ok=True); shutil.copyfile('quiz_game_questions.txt', 'Quiz Game/quiz_game_questions.txt')"
python quiz_game.py
```

## Question data format

```text
Question|Option 1|Option 2|Option 3|Option 4|Correct answer
What is the capital of India?|Mumbai|New Delhi|Kolkata|Chennai|New Delhi
```

## Implementation notes

[quiz_game.py](quiz_game.py) handles the quiz and [quiz_game_questions.txt](quiz_game_questions.txt) contains the questions. The ten-second rule is checked after input returns, rather than interrupting input automatically. Invalid option numbers still need defensive handling.

**Learning goals:** structured data parsing, input validation, loops and simple state management. Automated tests are not documented.
