# Power BI Web Quiz

A Flask-powered web quiz app for practicing Power BI certification concepts — covering DAX, Power Query, data modeling, the Power BI Service, and more. Questions are randomized per session and scored at the end.

![screenshot](assets/screenshots/powerbi-quiz.png)

## Features

- 12+ multiple-choice questions covering Power BI exam topics
- Randomized question order each session
- Session-based scoring (Flask sessions)
- Multi-page flow: Start → Questions → Results
- Clean, responsive HTML/CSS UI
- Jinja2 templating for dynamic question rendering
- Topics covered: DAX functions, Power Query (Merge/Append), data modeling, cardinality, field parameters, sensitivity labels, workspace roles, time intelligence

## Tech Stack

| Layer | Technology |
|---|---|
| Backend | Python 3 + Flask |
| Templating | Jinja2 |
| Frontend | HTML/CSS |
| State | Flask sessions |

## Local Setup

**Prerequisites:** Python 3.8+

```bash
pip install flask
python app.py
# Open http://localhost:5000
```

## Project Structure

```
├── app.py                          # Flask app + quiz logic + routes
├── app_config.py                   # Configuration settings
├── templates/
│   ├── start.html                  # Quiz start/landing page
│   ├── question.html               # Per-question view
│   └── results.html                # Score results page
├── static/
│   └── style.css                   # Stylesheet
└── src/
    └── components/
        └── MyInputComponent.js     # JS input helpers
```

## Routes

| Route | Description |
|---|---|
| `/` | Start page |
| `/question/<int:q_num>` | Individual question |
| `/results` | Score summary |
| `/reset` | Restart quiz |

## Extending the Quiz

To add questions, append to the `questions` list in `app.py`:

```python
{
    "question": "Your question here?",
    "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
    "correct_answer": "B",
    "time_limit": 30
}
```

## About

Built by Kareem Bullard as part of the King Projects portfolio — demonstrating full-stack Python web development with Flask, Jinja2 templating, and server-side session management. Great example of building practical learning tools with Python.
