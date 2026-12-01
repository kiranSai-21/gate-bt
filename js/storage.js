const STORAGE_KEY = 'gate_bt_2027_progress_v1';

const defaultState = () => ({
  version: 1,
  theme: 'light',
  attempts: {},       // { [qid]: { correct: bool, score: number, lastAttempted: ISO, attemptsCount: number, timeSpentSec: number } }
  incorrectIds: [],   // array of qids currently in the Incorrect review list
  bookmarkedIds: [],  // array of bookmarked qids
  dailyActivity: {},  // { "YYYY-MM-DD": { attempted: number, correct: number, score: number } }
  totalTimeSec: 0
});

export function loadProgress() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (!raw) return defaultState();
    const parsed = JSON.parse(raw);
    return { ...defaultState(), ...parsed };
  } catch {
    return defaultState();
  }
}

export function saveProgress(state) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

export function clearProgress() {
  const fresh = defaultState();
  saveProgress(fresh);
  return fresh;
}

export function todayKey() {
  return new Date().toISOString().slice(0, 10);
}

export function recordAttempt(state, qid, isCorrect, scoreDelta, timeSpentSec = 0, userAnswer = null) {
  const prev = state.attempts[qid] || { attemptsCount: 0, timeSpentSec: 0 };
  state.attempts[qid] = {
    correct: isCorrect,
    score: scoreDelta,
    userAnswer,
    lastAttempted: new Date().toISOString(),
    attemptsCount: prev.attemptsCount + 1,
    timeSpentSec: prev.timeSpentSec + timeSpentSec
  };
  state.totalTimeSec = (state.totalTimeSec || 0) + timeSpentSec;

  if (isCorrect) {
    state.incorrectIds = state.incorrectIds.filter(id => id !== qid);
  } else if (!state.incorrectIds.includes(qid)) {
    state.incorrectIds.push(qid);
  }

  const day = todayKey();
  const d = state.dailyActivity[day] || { attempted: 0, correct: 0, score: 0 };
  d.attempted += 1;
  if (isCorrect) d.correct += 1;
  d.score = Number((d.score + scoreDelta).toFixed(4));
  state.dailyActivity[day] = d;

  saveProgress(state);
  return state;
}

export function toggleBookmark(state, qid) {
  if (state.bookmarkedIds.includes(qid)) {
    state.bookmarkedIds = state.bookmarkedIds.filter(id => id !== qid);
  } else {
    state.bookmarkedIds.push(qid);
  }
  saveProgress(state);
  return state;
}

export function computeStreak(dailyActivity) {
  const days = Object.keys(dailyActivity).filter(d => dailyActivity[d].attempted > 0).sort();
  if (days.length === 0) return 0;

  let streak = 0;
  const cursor = new Date();
  // Check today; if no activity today yet, start checking from yesterday
  const today = cursor.toISOString().slice(0, 10);
  if (!dailyActivity[today] || dailyActivity[today].attempted === 0) {
    cursor.setDate(cursor.getDate() - 1);
  }

  while (true) {
    const key = cursor.toISOString().slice(0, 10);
    if (dailyActivity[key] && dailyActivity[key].attempted > 0) {
      streak += 1;
      cursor.setDate(cursor.getDate() - 1);
    } else {
      break;
    }
  }
  return streak;
}

export function exportProgressJSON(state) {
  const blob = new Blob([JSON.stringify(state, null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = document.createElement('a');
  a.href = url;
  a.download = `gate-bt-progress-${todayKey()}.json`;
  a.click();
  URL.revokeObjectURL(url);
}

export function importProgressJSON(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => {
      try {
        const parsed = JSON.parse(reader.result);
        if (!parsed || typeof parsed !== 'object' || !parsed.attempts) {
          reject(new Error('Invalid progress backup file.'));
          return;
        }
        const merged = { ...defaultState(), ...parsed };
        saveProgress(merged);
        resolve(merged);
      } catch (err) {
        reject(err);
      }
    };
    reader.onerror = () => reject(reader.error);
    reader.readAsText(file);
  });
}
