import {
  loadProgress, saveProgress, clearProgress, recordAttempt,
  toggleBookmark, computeStreak, exportProgressJSON, importProgressJSON
} from './storage.js';
import { renderMath } from './katex-render.js';

const CORE_BT_SECTIONS = new Set([
  'General Biology',
  'Genetics, Cellular and Molecular Biology',
  'Fundamentals of Biological Engineering',
  'Plant, Animal and Microbial Biotechnology',
  'Recombinant DNA Technology and Other Tools'
]);

let allQuestions = [];
let formulasData = {};
let progress = loadProgress();

let currentView = 'practice'; // practice | incorrect | bookmarked | progress | about
let currentSectionTab = 'General Aptitude'; // General Aptitude | Engineering Mathematics | Core Biotechnology
let filteredQuestions = [];
let currentIndex = 0;
let questionStartTime = Date.now();
let currentSelection = null; // string for MCQ, Set for MSQ, string for NAT
let isSubmitted = false;

// DOM Refs
const els = {
  themeToggle: document.getElementById('theme-toggle'),
  navTabs: document.querySelectorAll('.nav-tab'),
  badgeIncorrect: document.getElementById('badge-incorrect'),
  badgeBookmarked: document.getElementById('badge-bookmarked'),
  viewQuestions: document.getElementById('view-questions'),
  viewProgress: document.getElementById('view-progress'),
  viewAbout: document.getElementById('view-about'),
  sectionTabsWrap: document.getElementById('section-tabs'),
  sectionTabs: document.querySelectorAll('.section-tab'),
  reviewBanner: document.getElementById('review-banner'),
  reviewTitle: document.getElementById('review-title'),
  reviewSubtitle: document.getElementById('review-subtitle'),
  filterSearch: document.getElementById('filter-search'),
  filterTopic: document.getElementById('filter-topic'),
  filterYear: document.getElementById('filter-year'),
  filterMarks: document.getElementById('filter-marks'),
  filterType: document.getElementById('filter-type'),
  filterNeg: document.getElementById('filter-neg'),
  btnResetFilters: document.getElementById('btn-reset-filters'),
  questionCount: document.getElementById('question-count'),
  formulasPanel: document.getElementById('formulas-panel'),
  formulasToggle: document.getElementById('formulas-toggle'),
  formulasTopicName: document.getElementById('formulas-topic-name'),
  formulasChevron: document.getElementById('formulas-chevron'),
  formulasBody: document.getElementById('formulas-body'),
  questionStage: document.getElementById('question-stage'),
  statsCards: document.getElementById('stats-cards'),
  progressChart: document.getElementById('progress-chart'),
  weakTopicsList: document.getElementById('weak-topics-list'),
  topicBreakdownTable: document.getElementById('topic-breakdown-table'),
  btnExport: document.getElementById('btn-export'),
  inputImport: document.getElementById('input-import'),
  btnClearData: document.getElementById('btn-clear-data')
};

function applyTheme(theme) {
  document.documentElement.setAttribute('data-theme', theme);
  els.themeToggle.textContent = theme === 'dark' ? '☀️' : '🌙';
  progress.theme = theme;
  saveProgress(progress);
}

function getAppSection(q) {
  if (q.section === 'General Aptitude') return 'General Aptitude';
  if (q.section === 'Engineering Mathematics') return 'Engineering Mathematics';
  return 'Core Biotechnology';
}

function updateNavBadges() {
  els.badgeIncorrect.textContent = progress.incorrectIds.length;
  els.badgeBookmarked.textContent = progress.bookmarkedIds.length;
}

function populateTopicFilter() {
  let pool = allQuestions;
  if (currentView === 'practice') {
    pool = allQuestions.filter(q => getAppSection(q) === currentSectionTab);
  } else if (currentView === 'incorrect') {
    pool = allQuestions.filter(q => progress.incorrectIds.includes(q.id));
  } else if (currentView === 'bookmarked') {
    pool = allQuestions.filter(q => progress.bookmarkedIds.includes(q.id));
  }

  const topics = [...new Set(pool.map(q => q.topic).filter(Boolean))].sort();
  const prev = els.filterTopic.value;
  els.filterTopic.innerHTML = '<option value="ALL">All Topics</option>' +
    topics.map(t => `<option value="${t}">${t}</option>`).join('');
  if (topics.includes(prev)) {
    els.filterTopic.value = prev;
  } else {
    els.filterTopic.value = 'ALL';
  }
}

function updateFormulasPanel() {
  const topic = els.filterTopic.value;
  if (
    currentView !== 'practice' ||
    currentSectionTab !== 'Engineering Mathematics' ||
    topic === 'ALL' ||
    !formulasData[topic]
  ) {
    els.formulasPanel.classList.add('hidden');
    return;
  }
  const data = formulasData[topic];
  els.formulasTopicName.textContent = topic;
  els.formulasBody.innerHTML = data.items.map(item => `
    <div class="formula-item">
      <h4>${item.title}</h4>
      <p>${item.content}</p>
    </div>
  `).join('');
  renderMath(els.formulasBody);
  els.formulasPanel.classList.remove('hidden');
}

function applyFilters(resetIdx = true) {
  const search = els.filterSearch.value.trim().toLowerCase();
  const topic = els.filterTopic.value;
  const year = els.filterYear.value;
  const marks = els.filterMarks.value;
  const type = els.filterType.value;
  const negOnly = els.filterNeg.checked;

  filteredQuestions = allQuestions.filter(q => {
    if (currentView === 'practice' && getAppSection(q) !== currentSectionTab) return false;
    if (currentView === 'incorrect' && !progress.incorrectIds.includes(q.id)) return false;
    if (currentView === 'bookmarked' && !progress.bookmarkedIds.includes(q.id)) return false;
    if (topic !== 'ALL' && q.topic !== topic) return false;
    if (year !== 'ALL' && String(q.year) !== year) return false;
    if (marks !== 'ALL' && String(q.marks) !== marks) return false;
    if (type !== 'ALL' && q.type !== type) return false;
    if (negOnly && q.negative_marking.negative <= 0) return false;
    if (search) {
      const hay = `${q.id} ${q.topic} ${q.subtopic} ${q.question_text}`.toLowerCase();
      if (!hay.includes(search)) return false;
    }
    return true;
  });

  els.questionCount.textContent = `${filteredQuestions.length} question${filteredQuestions.length === 1 ? '' : 's'}`;
  updateFormulasPanel();

  if (resetIdx) currentIndex = 0;
  if (currentIndex >= filteredQuestions.length) currentIndex = Math.max(0, filteredQuestions.length - 1);

  renderCurrentQuestion();
}

function renderCurrentQuestion() {
  if (filteredQuestions.length === 0) {
    els.questionStage.innerHTML = `
      <div class="question-card empty-state">
        No questions match your current filters.
      </div>
    `;
    return;
  }

  const q = filteredQuestions[currentIndex];
  const prevAttempt = currentView !== 'incorrect' ? progress.attempts[q.id] : null;
  isSubmitted = Boolean(prevAttempt);
  if (q.type === 'MSQ') {
    currentSelection = prevAttempt && Array.isArray(prevAttempt.userAnswer)
      ? new Set(prevAttempt.userAnswer)
      : new Set();
  } else {
    currentSelection = prevAttempt ? prevAttempt.userAnswer : null;
  }
  questionStartTime = Date.now();

  const isBookmarked = progress.bookmarkedIds.includes(q.id);
  const negLabel = q.negative_marking.negative > 0
    ? `−${q.negative_marking.negative_display} neg`
    : 'No negative marking';

  const imagesHtml = (q.images && q.images.length)
    ? `<div class="q-images">${q.images.map(src => `<img src="${src.replace(/^\//, '')}" alt="Question diagram" loading="lazy" />`).join('')}</div>`
    : '';

  let inputHtml = '';
  if (q.type === 'MCQ' || q.type === 'MSQ') {
    const inputType = q.type === 'MCQ' ? 'radio' : 'checkbox';
    inputHtml = `<div class="options-list">` +
      Object.entries(q.options).map(([key, opt]) => {
        const optImg = opt.image ? `<img class="option-img" src="${opt.image.replace(/^\//, '')}" alt="Option ${key}" />` : '';
        const isChecked = q.type === 'MCQ'
          ? currentSelection === key
          : currentSelection.has(key);
        return `
          <label class="option-item ${isChecked ? 'selected' : ''}" data-key="${key}">
            <input type="${inputType}" name="q-opt" value="${key}" ${isChecked ? 'checked' : ''} ${isSubmitted ? 'disabled' : ''} />
            <span class="option-key">${key}.</span>
            <div class="option-content">
              <span>${opt.text || ''}</span>
              ${optImg}
            </div>
          </label>
        `;
      }).join('') +
    `</div>`;
  } else {
    const natVal = prevAttempt && prevAttempt.userAnswer !== null && prevAttempt.userAnswer !== undefined ? prevAttempt.userAnswer : '';
    inputHtml = `
      <div class="nat-input-wrap">
        <label for="nat-input" class="muted">Enter numerical answer:</label><br/>
        <input type="number" step="any" id="nat-input" placeholder="e.g. 25 or 0.167" value="${natVal}" ${isSubmitted ? 'disabled' : ''} />
      </div>
    `;
  }

  els.questionStage.innerHTML = `
    <div class="question-card">
      <div class="q-header">
        <div class="q-badges">
          <span class="badge badge-primary">${q.id}</span>
          <span class="badge">${q.topic}</span>
          <span class="badge">${q.marks} Mark${q.marks > 1 ? 's' : ''}</span>
          <span class="badge">${q.type}</span>
          <span class="badge ${q.negative_marking.negative > 0 ? 'badge-warn' : ''}">${negLabel}</span>
        </div>
        <button id="btn-bookmark" class="bookmark-btn ${isBookmarked ? 'active' : ''}">
          ${isBookmarked ? '★ Bookmarked' : '☆ Bookmark'}
        </button>
      </div>

      <div class="q-text">${q.question_text}</div>
      ${imagesHtml}
      ${inputHtml}

      <div class="q-actions">
        <div class="q-actions-left">
          <button id="btn-submit" class="btn btn-primary">Submit Answer</button>
          <button id="btn-skip" class="btn btn-secondary">Skip</button>
        </div>
        <div class="q-actions-right">
          <button id="btn-prev" class="btn btn-secondary" ${currentIndex === 0 ? 'disabled' : ''}>← Prev</button>
          <span class="badge">${currentIndex + 1} / ${filteredQuestions.length}</span>
          <button id="btn-next" class="btn btn-secondary" ${currentIndex >= filteredQuestions.length - 1 ? 'disabled' : ''}>Next →</button>
        </div>
      </div>

      <div id="feedback-area"></div>
    </div>
  `;

  renderMath(els.questionStage);

  if (prevAttempt) {
    const userAnsDisplay = Array.isArray(prevAttempt.userAnswer)
      ? prevAttempt.userAnswer.join(', ')
      : String(prevAttempt.userAnswer ?? '');
    renderFeedback(q, prevAttempt.correct, prevAttempt.score, userAnsDisplay);
    document.getElementById('btn-submit').disabled = true;
  }

  // Wire option listeners
  if (q.type === 'MCQ') {
    els.questionStage.querySelectorAll('input[name="q-opt"]').forEach(inp => {
      inp.addEventListener('change', () => {
        if (isSubmitted) return;
        currentSelection = inp.value;
        els.questionStage.querySelectorAll('.option-item').forEach(el => {
          el.classList.toggle('selected', el.dataset.key === currentSelection);
        });
      });
    });
  } else if (q.type === 'MSQ') {
    els.questionStage.querySelectorAll('input[name="q-opt"]').forEach(inp => {
      inp.addEventListener('change', () => {
        if (isSubmitted) return;
        if (inp.checked) currentSelection.add(inp.value);
        else currentSelection.delete(inp.value);
        inp.closest('.option-item').classList.toggle('selected', inp.checked);
      });
    });
  }

  document.getElementById('btn-bookmark').addEventListener('click', () => {
    toggleBookmark(progress, q.id);
    updateNavBadges();
    const active = progress.bookmarkedIds.includes(q.id);
    const btn = document.getElementById('btn-bookmark');
    btn.classList.toggle('active', active);
    btn.textContent = active ? '★ Bookmarked' : '☆ Bookmark';
  });

  document.getElementById('btn-submit').addEventListener('click', () => handleSubmit(q));
  document.getElementById('btn-skip').addEventListener('click', () => {
    if (currentIndex < filteredQuestions.length - 1) {
      currentIndex += 1;
      renderCurrentQuestion();
    }
  });
  document.getElementById('btn-prev').addEventListener('click', () => {
    if (currentIndex > 0) {
      currentIndex -= 1;
      renderCurrentQuestion();
    }
  });
  document.getElementById('btn-next').addEventListener('click', () => {
    if (currentIndex < filteredQuestions.length - 1) {
      currentIndex += 1;
      renderCurrentQuestion();
    }
  });
}

function renderFeedback(q, isCorrect, scoreDelta, userAnsDisplay) {
  if (q.type === 'MCQ' || q.type === 'MSQ') {
    const expectedSet = new Set(Array.isArray(q.correct_answer) ? q.correct_answer : [q.correct_answer]);
    els.questionStage.querySelectorAll('.option-item').forEach(el => {
      const k = el.dataset.key;
      if (expectedSet.has(k)) el.classList.add('correct');
      else if (el.classList.contains('selected')) el.classList.add('wrong');
    });
  }

  const officialDisp = q.type === 'NAT'
    ? q.correct_answer.display
    : (Array.isArray(q.correct_answer) ? q.correct_answer.join(', ') : q.correct_answer);

  const scoreStr = scoreDelta >= 0 ? `+${scoreDelta}` : `${Number(scoreDelta).toFixed(2)}`;
  const explanationText = q.explanation || `Official answer is ${officialDisp} (${q.topic} — ${q.subtopic}).`;
  const feedbackArea = document.getElementById('feedback-area');
  feedbackArea.innerHTML = `
    <div class="feedback-box ${isCorrect ? 'correct' : 'incorrect'}">
      <strong>${isCorrect ? '✅ Correct!' : '❌ Incorrect'}</strong> (Score: <strong>${scoreStr}</strong>)
      <div class="feedback-meta">
        Your answer: <strong>${userAnsDisplay}</strong> • Official answer: <strong>${officialDisp}</strong> •
        <a href="${q.source_link}" target="_blank" rel="noopener noreferrer">Official Paper</a> |
        <a href="${q.key_link}" target="_blank" rel="noopener noreferrer">Official Key</a>
      </div>
      <div class="feedback-explanation" style="margin-top:0.55rem;padding-top:0.55rem;border-top:1px solid var(--border);font-size:0.9rem;">
        <strong>Explanation:</strong> ${explanationText}
      </div>
    </div>
  `;
  renderMath(feedbackArea);
}

function handleSubmit(q) {
  if (isSubmitted) return;

  let isCorrect = false;
  let userAnsDisplay = '';
  let userAnswerRaw = null;

  if (q.type === 'MCQ') {
    if (!currentSelection) {
      alert('Please select an option before submitting, or click Skip.');
      return;
    }
    userAnsDisplay = currentSelection;
    userAnswerRaw = currentSelection;
    isCorrect = currentSelection === q.correct_answer;
  } else if (q.type === 'MSQ') {
    if (currentSelection.size === 0) {
      alert('Please select one or more options before submitting, or click Skip.');
      return;
    }
    const chosen = [...currentSelection].sort();
    const expected = [...q.correct_answer].sort();
    userAnsDisplay = chosen.join(', ');
    userAnswerRaw = chosen;
    isCorrect = chosen.length === expected.length && chosen.every((v, i) => v === expected[i]);
  } else {
    const raw = document.getElementById('nat-input').value.trim();
    if (raw === '') {
      alert('Please enter a numerical value before submitting, or click Skip.');
      return;
    }
    const val = Number(raw);
    userAnsDisplay = raw;
    userAnswerRaw = raw;
    isCorrect = val >= q.correct_answer.min && val <= q.correct_answer.max;
  }

  isSubmitted = true;
  const elapsed = Math.max(1, Math.round((Date.now() - questionStartTime) / 1000));
  const scoreDelta = isCorrect ? q.negative_marking.positive : -q.negative_marking.negative;

  recordAttempt(progress, q.id, isCorrect, scoreDelta, elapsed, userAnswerRaw);
  updateNavBadges();

  els.questionStage.querySelectorAll('input[name="q-opt"], #nat-input').forEach(el => {
    el.disabled = true;
  });
  renderFeedback(q, isCorrect, scoreDelta, userAnsDisplay);
  document.getElementById('btn-submit').disabled = true;
}

function renderProgressDashboard() {
  const attemptedEntries = Object.entries(progress.attempts);
  const totalAttempted = attemptedEntries.length;
  const totalCorrect = attemptedEntries.filter(([, a]) => a.correct).length;
  const accuracy = totalAttempted ? ((totalCorrect / totalAttempted) * 100).toFixed(1) : '0.0';
  const netScore = attemptedEntries.reduce((sum, [, a]) => sum + a.score, 0).toFixed(2);
  const streak = computeStreak(progress.dailyActivity);

  els.statsCards.innerHTML = `
    <div class="stat-card"><div class="stat-value">${totalAttempted} / ${allQuestions.length}</div><div class="stat-label">Questions Attempted</div></div>
    <div class="stat-card"><div class="stat-value">${accuracy}%</div><div class="stat-label">Overall Accuracy</div></div>
    <div class="stat-card"><div class="stat-value">${netScore}</div><div class="stat-label">Net Score</div></div>
    <div class="stat-card"><div class="stat-value">${streak} day${streak === 1 ? '' : 's'}</div><div class="stat-label">Daily Practice Streak</div></div>
  `;

  // Topic breakdown
  const topicStats = {};
  for (const q of allQuestions) {
    if (!topicStats[q.topic]) topicStats[q.topic] = { section: getAppSection(q), total: 0, attempted: 0, correct: 0 };
    topicStats[q.topic].total += 1;
    const att = progress.attempts[q.id];
    if (att) {
      topicStats[q.topic].attempted += 1;
      if (att.correct) topicStats[q.topic].correct += 1;
    }
  }

  const weak = Object.entries(topicStats)
    .filter(([, s]) => s.attempted > 0 && (s.correct / s.attempted) < 0.6)
    .sort((a, b) => (a[1].correct / a[1].attempted) - (b[1].correct / b[1].attempted));

  els.weakTopicsList.innerHTML = weak.length
    ? `<ul>${weak.map(([t, s]) => `<li><strong>${t}</strong>: ${((s.correct / s.attempted) * 100).toFixed(0)}% (${s.correct}/${s.attempted})</li>`).join('')}</ul>`
    : `<p class="muted">No weak topics yet. Attempt more questions to see insights.</p>`;

  els.topicBreakdownTable.innerHTML = `
    <table class="breakdown-table">
      <thead><tr><th>Section</th><th>Topic</th><th>Attempted</th><th>Accuracy</th></tr></thead>
      <tbody>
        ${Object.entries(topicStats).map(([t, s]) => {
          const acc = s.attempted ? `${((s.correct / s.attempted) * 100).toFixed(0)}%` : '—';
          return `<tr><td>${s.section}</td><td>${t}</td><td>${s.attempted} / ${s.total}</td><td>${acc}</td></tr>`;
        }).join('')}
      </tbody>
    </table>
  `;

  // SVG Progress Chart toward Feb 2027
  const days = Object.keys(progress.dailyActivity).sort();
  let cum = 0;
  const points = days.map((d, i) => {
    cum += progress.dailyActivity[d].attempted;
    return { x: i, y: cum, label: d };
  });
  const maxY = Math.max(allQuestions.length, cum, 10);
  const w = 420, h = 160, pad = 24;
  const poly = points.length
    ? points.map((p, i) => {
        const x = pad + (i / Math.max(1, points.length - 1)) * (w - 2 * pad);
        const y = h - pad - (p.y / maxY) * (h - 2 * pad);
        return `${x.toFixed(1)},${y.toFixed(1)}`;
      }).join(' ')
    : `${pad},${h - pad}`;

  els.progressChart.innerHTML = `
    <svg viewBox="0 0 ${w} ${h}" role="img" aria-label="Cumulative questions attempted">
      <line x1="${pad}" y1="${h - pad}" x2="${w - pad}" y2="${h - pad}" stroke="currentColor" opacity="0.25" />
      <line x1="${pad}" y1="${pad}" x2="${pad}" y2="${h - pad}" stroke="currentColor" opacity="0.25" />
      <polyline fill="none" stroke="var(--primary)" stroke-width="3" points="${poly}" />
      <text x="${pad}" y="${h - 6}" font-size="10" fill="currentColor" opacity="0.7">Start</text>
      <text x="${w - pad - 55}" y="${h - 6}" font-size="10" fill="currentColor" opacity="0.7">Feb 2027</text>
      <text x="${pad + 4}" y="${pad + 10}" font-size="10" fill="currentColor" opacity="0.7">${cum} / ${allQuestions.length} solved</text>
    </svg>
  `;
}

function switchView(view) {
  currentView = view;
  els.navTabs.forEach(t => t.classList.toggle('active', t.dataset.view === view));

  els.viewQuestions.classList.toggle('hidden', !['practice', 'incorrect', 'bookmarked'].includes(view));
  els.viewProgress.classList.toggle('hidden', view !== 'progress');
  els.viewAbout.classList.toggle('hidden', view !== 'about');

  if (view === 'progress') {
    renderProgressDashboard();
    return;
  }
  if (view === 'about') return;

  els.sectionTabsWrap.classList.toggle('hidden', view !== 'practice');
  els.reviewBanner.classList.toggle('hidden', view === 'practice');

  if (view === 'incorrect') {
    els.reviewTitle.textContent = 'Incorrect Questions Review';
    els.reviewSubtitle.textContent = 'Reattempt questions you missed. Answering correctly removes them from this list.';
  } else if (view === 'bookmarked') {
    els.reviewTitle.textContent = 'Bookmarked Questions';
    els.reviewSubtitle.textContent = 'Your saved questions for quick revision.';
  }

  populateTopicFilter();
  applyFilters(true);
}

async function init() {
  applyTheme(progress.theme || 'light');
  updateNavBadges();

  const [qRes, fRes] = await Promise.all([
    fetch('data/questions.json'),
    fetch('data/formulas_concepts.json')
  ]);
  allQuestions = await qRes.json();
  formulasData = await fRes.json();

  // Event listeners
  els.themeToggle.addEventListener('click', () => {
    applyTheme(progress.theme === 'dark' ? 'light' : 'dark');
  });

  els.navTabs.forEach(tab => {
    tab.addEventListener('click', () => switchView(tab.dataset.view));
  });

  els.sectionTabs.forEach(tab => {
    tab.addEventListener('click', () => {
      currentSectionTab = tab.dataset.section;
      els.sectionTabs.forEach(t => t.classList.toggle('active', t === tab));
      populateTopicFilter();
      applyFilters(true);
    });
  });

  [els.filterTopic, els.filterYear, els.filterMarks, els.filterType, els.filterNeg].forEach(el => {
    el.addEventListener('change', () => applyFilters(true));
  });
  els.filterSearch.addEventListener('input', () => applyFilters(true));

  els.btnResetFilters.addEventListener('click', () => {
    els.filterSearch.value = '';
    els.filterTopic.value = 'ALL';
    els.filterYear.value = 'ALL';
    els.filterMarks.value = 'ALL';
    els.filterType.value = 'ALL';
    els.filterNeg.checked = false;
    applyFilters(true);
  });

  els.formulasToggle.addEventListener('click', () => {
    const expanded = els.formulasToggle.getAttribute('aria-expanded') === 'true';
    els.formulasToggle.setAttribute('aria-expanded', String(!expanded));
    els.formulasBody.classList.toggle('hidden', expanded);
    els.formulasChevron.textContent = expanded ? '▼' : '▲';
  });

  els.btnExport.addEventListener('click', () => exportProgressJSON(progress));
  els.inputImport.addEventListener('change', async (e) => {
    const file = e.target.files[0];
    if (!file) return;
    try {
      progress = await importProgressJSON(file);
      updateNavBadges();
      renderProgressDashboard();
      alert('Progress imported successfully!');
    } catch (err) {
      alert('Import failed: ' + err.message);
    }
    e.target.value = '';
  });

  els.btnClearData.addEventListener('click', () => {
    if (confirm('Are you sure you want to erase all your progress? This cannot be undone unless you exported a backup.')) {
      progress = clearProgress();
      updateNavBadges();
      renderProgressDashboard();
    }
  });

  if ('serviceWorker' in navigator) {
    navigator.serviceWorker.register('sw.js').catch(() => {});
  }

  switchView('practice');
}

init();
