# Staging Notes — PowerBI Quiz

This folder already had its own README.md, .gitignore, and screenshots
before this staging pass — it's the most GitHub-ready item in the whole
batch. This note is just the deploy plan; see README.md for what the app
actually is.

## Status: ready to push AND ready to deploy live

This is a real Flask app (`app.py` + `app_config.py`, Jinja templates,
static CSS, session-based quiz state). It doesn't need any rewriting —
just a `pip install flask` and a host.

## Fastest path to a live demo link

1. `git init`, commit, push to a new GitHub repo (keep the existing
   `.gitignore` as-is).
2. Add a `requirements.txt` if one isn't already there (just `flask` at
   minimum — check `app.py`'s imports for anything else).
3. Deploy to a free tier:
   - **Render.com** — connect the GitHub repo, it auto-detects Flask via a
     `Procfile` or a simple start command (`gunicorn app:app`), free tier
     sleeps after inactivity but wakes on request.
   - **PythonAnywhere** — good for a single small Flask app, slightly more
     manual setup (upload/clone + configure a WSGI file) but very stable
     free tier for this kind of app.
   - **Railway** — similar to Render, usage-based free credits.
4. Once live, add the URL to the README and to your CV/portfolio — this
   closes out the "deploy powerbi-quiz" item from your career plan.

## One thing to fix before deploying

`app.secret_key` in `app.py` is currently a placeholder string
(`'your_very_secret_key_123!@#'`). Replace it with a real random secret
(e.g. `python -c "import secrets; print(secrets.token_hex(32))"`) and load
it from an environment variable rather than hardcoding it, especially
since this is about to become public on GitHub.
