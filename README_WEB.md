# Word Guesser — Web Version

This project includes a small Flask web UI so you can play the word guessing game in your browser.

Quick start (macOS / zsh):

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Then open http://127.0.0.1:5000 in your browser.

Files added for the web UI:
- `app.py` — Flask server with `/api/start` and `/api/guess` endpoints
- `templates/index.html` — browser UI
- `static/script.js` — client JavaScript
- `static/styles.css` — minimal styles

The original CLI game remains as `main.py`.

If you want me to update the original `README.md` directly, I can modify it instead of adding this file.
