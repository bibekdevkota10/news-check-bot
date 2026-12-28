# News Check Bot

A Telegram bot that helps people check posts before sharing them.
Version one: forward a post in a private chat and get related fact-checks with links. It does not decide truth itself.

## Run it
1. Install Python 3.10 or newer.
2. `python -m venv .venv`
3. Activate it: `.venv\Scripts\activate` (Windows) or `source .venv/bin/activate` (Mac/Linux)
4. `pip install -r requirements.txt`
5. Copy `.env.example` to `.env` and add your bot token and a Google API key (enable "Fact Check Tools API" in Google Cloud Console). ANTHROPIC_API_KEY is optional, paid, and sends the cleaned post text to Anthropic.
6. `python bot.py`

On Mac/Linux, use `python3` in step 2 if `python` is not found.

## Put it on GitHub
Create an empty repository on github.com (no README), then run:

    git init
    git add .
    git status        # .env must NOT be in this list
    git commit -m "Start news check bot"
    git branch -M main
    git remote add origin https://github.com/YOUR-USERNAME/news-check-bot.git
    git push -u origin main

## Test
`pip install pytest` then `python -m pytest`

## Privacy
No user names or IDs are saved to disk. When someone presses "This is wrong", the claim is stored in `review.db`. Automatic cleaning can miss personal details, such as names in the text.
