# Power BI Renewal Rumble

A practice quiz for Power BI certification concepts — DAX, Power Query, data modeling, the Power BI Service, and more. 15 multiple-choice questions, randomized order, scored at the end.

![screenshot](assets/screenshots/powerbi-quiz.png)

## Web app (recommended)

**Live:** [https://kareembullard.github.io/powerbi-quiz/](https://kareembullard.github.io/powerbi-quiz/)

A single-page app (`index.html`) — no install, no server, works straight from GitHub Pages. Same 15 questions, same correct answers, same scoring and tiered results messages as the original Flask version, ported 1:1 (verified with a full quiz simulation covering both a perfect-score run and an all-wrong run).

One deliberate UX improvement over the original: instead of showing last question's feedback banner at the top of the *next* question's page (a side-effect of how Flask sessions carried it forward), answering now shows correct/incorrect feedback immediately on the same question — the selected option and the actual correct option are both highlighted, then you click "Next Question" to continue. Same quiz, clearer flow.

- 15 multiple-choice questions covering Power BI exam topics
- Randomized question order each attempt (client-side shuffle)
- Immediate answer feedback with correct/incorrect highlighting
- Progress bar + running score
- Tiered results messages (≥80% / ≥60% / below)
- Topics: DAX functions, Power Query (Merge/Append), data modeling, cardinality, field parameters, sensitivity labels, workspace roles, time intelligence, schema design

## Run locally

Just open `index.html` in a browser — no build step, no server required.

## Flask version (legacy, still here)

`app.py` + `app_config.py` + `templates/` — the original server-rendered version, using Flask sessions to track quiz state per visitor. Still functional locally:

```bash
pip install flask
python app.py
# Open http://localhost:5000
```

Not deployed anywhere — `DEPLOY_NOTES.md` has notes on Render/PythonAnywhere/Railway if you ever want to run the server-rendered version live instead of the static one above. The static web app above is the easier path for day-to-day use — no server to keep running, no session store, and it's what's actually live on GitHub Pages.

### Extending the question bank

The Flask version's questions live in the `questions` list in `app.py`; the web app's live in the `QUESTIONS` array in `index.html`. Same shape in both:

```python
{
    "question": "Your question here?",
    "options": {"A": "...", "B": "...", "C": "...", "D": "..."},
    "correct_answer": "B",
    "time_limit": 30  # present for both, not enforced by either version yet
}
```

## About

Built by Kareem Bullard as part of the King Projects portfolio.
