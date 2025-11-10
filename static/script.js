async function api(path, method = 'GET', body) {
  const res = await fetch(path, {
    method,
    headers: { 'Content-Type': 'application/json' },
    body: body ? JSON.stringify(body) : undefined,
  });
  return res.json().then(j => ({ ok: res.ok, json: j }));
}

const statusEl = document.getElementById('status');
const wordEl = document.getElementById('word');
const attemptsEl = document.getElementById('attempts');
const usedEl = document.getElementById('used');
const startBtn = document.getElementById('start');
const guessBtn = document.getElementById('guess');
const letterInput = document.getElementById('letter');

startBtn.addEventListener('click', async () => {
  const r = await api('/api/start', 'POST');
  if (r.ok) {
    statusEl.textContent = 'Spiel läuft...';
    render(r.json);
  } else {
    statusEl.textContent = r.json.error || 'Fehler';
  }
});

guessBtn.addEventListener('click', async () => {
  const l = letterInput.value.trim();
  if (!l) return;
  const r = await api('/api/guess', 'POST', { letter: l });
  if (!r.ok) {
    statusEl.textContent = r.json.error || 'Fehler';
  } else {
    render(r.json);
    if (r.json.finished) {
      statusEl.textContent = r.json.won ? 'Du hast gewonnen! 🎉' : `Verloren. Das Wort war: ${r.json.word}`;
    }
  }
  letterInput.value = '';
  letterInput.focus();
});

function render(state) {
  wordEl.textContent = state.guessed.join(' ');
  attemptsEl.textContent = state.attempts;
  usedEl.textContent = state.used_letters && state.used_letters.length ? state.used_letters.join(', ') : 'None';
}
