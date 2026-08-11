# powerbi-quiz

Flask web app — a Power BI practice quiz. Entry point is `app.py`.

Repo: https://github.com/kareembullard/powerbi-quiz

## Security

`app.secret_key` in `app.py` holds a real generated secret (`secrets.token_hex(32)`).
It was set **before** the first commit, so the old placeholder never entered git
history — do not go hunting for it or attempt a history rewrite.

Going forward: this key should move to an environment variable before any public
deploy. Reading it from `os.environ` with a dev-only fallback is the right shape.
Never commit a new hardcoded secret.

## Deploy

`DEPLOY_NOTES.md` in this repo has the target options (Render / PythonAnywhere /
Railway). Not yet deployed anywhere.

## Verification gap — highest-priority work in this repo

There is currently **no test, no lint, and no CI**. Nothing fails loudly when this
app breaks. Before deploying it anywhere public, it needs at minimum:

- a smoke test that imports the app, hits each route with the Flask test client, and
  asserts non-5xx
- `pytest` wired into a GitHub Actions workflow on push
- a `requirements.txt` that is actually accurate (verify against imports, don't assume)

Treat "it runs on my machine" as insufficient evidence that a change is safe.

## Note on duplicates

An older copy of this project existed at `_inbox\App Staging\03_PowerBI_Quiz_Webapp`.
It was identified as a duplicate and retired; its only unique content became
`DEPLOY_NOTES.md` here. This repo is the single source of truth.
