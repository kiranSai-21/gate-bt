# GATE BT Question Bank (GATE 2027)

A free, no-login, offline-capable (PWA) static web application for **GATE 2027 Biotechnology (BT)** preparation, featuring 260 official previous year questions (2023–2026) mapped to the revised GATE 2027 IIT Madras syllabus.

## Features
- **3 Core Sections:** General Aptitude, Engineering Mathematics, and Core Biotechnology.
- **Combinable Live Filters:** Topic, Year (2023–2026), Marks (1 or 2), Question Type (MCQ / MSQ / NAT), Negative Marking Only, and keyword search.
- **Formulas & Concepts:** Editable topic-wise formula & quick-recall panels rendered with KaTeX.
- **Exam-Realistic Practice:** Attempt-first design; answers and negative marking (`-1/3` for 1-mark MCQ, `-2/3` for 2-mark MCQ) appear only after submission. Supports Skip and Bookmarking.
- **Review Queues:** Dedicated **Incorrect** (auto-removes on correct reattempt) and **Bookmarked** sections.
- **Private Progress Dashboard:** Stored locally in `localStorage` with accuracy stats, daily streak, weak-topic highlights, SVG progress chart, and JSON Export/Import.

## Local Setup
Serve the repository root with any static HTTP server:
```bash
python -m http.server 8080
```
Then open `http://localhost:8080`.

## Data Format & Adding Questions
Questions live in `data/questions.json`. Each entry follows:
```json
{
  "id": "GATE-2026-BT-Q11",
  "year": 2026,
  "qno": 11,
  "paper": "BT",
  "section": "Engineering Mathematics",
  "topic": "Calculus",
  "subtopic": "Limits, continuity, and differentiability",
  "marks": 1,
  "type": "MCQ",
  "question_text": "...",
  "images": [],
  "options": { "A": { "text": "...", "image": null } },
  "correct_answer": "A",
  "negative_marking": { "positive": 1, "negative": 0.3333, "negative_display": "1/3", "partial_credit": false },
  "source_link": "https://...",
  "key_link": "https://..."
}
```
Formulas and concepts live in `data/formulas_concepts.json` keyed by topic name.
