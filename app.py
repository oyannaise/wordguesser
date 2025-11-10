from flask import Flask, jsonify, request, render_template, session
import random
from pathlib import Path

app = Flask(__name__)
app.secret_key = "dev-secret-for-local"  # safe for local testing


def load_words():
    p = Path(__file__).parent / "words.txt"
    with p.open(encoding="utf-8") as f:
        return [w.strip() for w in f if w.strip()]


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/start', methods=['POST'])
def api_start():
    words = load_words()
    word = random.choice(words)
    session['word'] = word
    session['guessed'] = ["_"] * len(word)
    session['attempts'] = 10
    session['used_letters'] = []
    return jsonify({
        'length': len(word),
        'guessed': session['guessed'],
        'attempts': session['attempts'],
        'used_letters': session['used_letters']
    })


@app.route('/api/guess', methods=['POST'])
def api_guess():
    data = request.get_json() or {}
    letter = (data.get('letter') or '').lower()
    if not letter.isalpha() or len(letter) != 1:
        return jsonify({'error': 'Please send a single letter.'}), 400

    if 'word' not in session:
        return jsonify({'error': 'Game not started.'}), 400

    word = session['word']
    guessed = session['guessed']
    attempts = session['attempts']
    used = set(session['used_letters'])

    if letter in used:
        return jsonify({'error': 'Letter already used.',
                        'guessed': guessed,
                        'attempts': attempts,
                        'used_letters': sorted(list(used))}), 400

    used.add(letter)
    if letter in word:
        for i, ch in enumerate(word):
            if ch == letter:
                guessed[i] = letter
    else:
        attempts -= 1

    session['guessed'] = guessed
    session['attempts'] = attempts
    session['used_letters'] = sorted(list(used))

    finished = '_' not in guessed or attempts <= 0
    result = {
        'guessed': guessed,
        'attempts': attempts,
        'used_letters': session['used_letters'],
        'finished': finished,
        'won': ('_' not in guessed)
    }
    if finished:
        result['word'] = word

    return jsonify(result)


if __name__ == '__main__':
    app.run(debug=True)
