# Quiz Arcade

Two practice quizzes in one app: Power BI certification concepts, and a "Systems & Habits" quiz on personal productivity frameworks. Timed questions, randomized order, a review screen, and per-quiz high scores.

![screenshot](assets/screenshots/powerbi-quiz.png)

## Web app (recommended)

**Live:** [https://kareembullard.github.io/powerbi-quiz/](https://kareembullard.github.io/powerbi-quiz/)

A single-page app (`index.html`) — no install, no server, works straight from GitHub Pages.

- **Two quizzes**, picked from a start-screen menu:
  - **Power BI Renewal Rumble** (15 questions) — DAX, Power Query, data modeling, cardinality, field parameters, sensitivity labels, workspace roles, time intelligence, schema design. Same questions and answers as the original Flask app, ported 1:1.
  - **Systems & Habits** (15 questions, new) — Values Ladder/Compass, Eisenhower Matrix, Pareto Principle, Wheel of Life, Habit Loop, Fogg Behavior Model, Tiny Habits, Accountability Ladder, GTD, Pomodoro, Seinfeld Strategy — drawn directly from my own "Guide to Building Life-Changing Systems" note.
- **Per-question countdown timer**, using the `timeLimit` each question already carried (the original Flask app tracked this field but never enforced it — this version does: the timer bar turns red in the final 25%, and running out submits the question as unanswered).
- **Review screen** after finishing — every question with your answer vs. the correct one, timeouts marked separately from wrong answers.
- **Per-quiz high scores**, saved in your browser's `localStorage`.
- Randomized question order each attempt (client-side shuffle), progress bar + running score, tiered results messages (≥80% / ≥60% / below).

## Run locally

Just open `index.html` in a browser — no build step, no server required.

## Flask version (legacy, still here)

`app.py` + `app_config.py` + `templates/` — the original server-rendered version, using Flask sessions to track quiz state per visitor, single quiz only. Still functional locally:

```bash
pip install flask
python app.py
# Open http://localhost:5000
```

Not deployed anywhere — `DEPLOY_NOTES.md` has notes on Render/PythonAnywhere/Railway if you ever want to run the server-rendered version live instead of the static one above.

### Extending the question bank

Each quiz lives as its own array in `index.html` (`POWERBI_QUESTIONS`, `SYSTEMS_QUESTIONS`), registered in the `QUIZZES` object. Same question shape as the Flask version:

```js
{
  question: "Your question here?",
  options: { A: "...", B: "...", C: "...", D: "..." },
  correctAnswer: "B",
  timeLimit: 30, // seconds, now enforced
}
```

Add a new array and a new entry in `QUIZZES` to add another quiz — the engine (timer, shuffle, scoring, review, high scores) is shared.

## About

Built by Kareem Bullard as part of the King Projects portfolio.
