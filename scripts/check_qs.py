import json, sys, io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

qs = json.load(open('data/questions_raw.json', 'r', encoding='utf-8'))
for q in qs:
    if q['year'] in [2024, 2025, 2026] and q['qno'] >= 11 and q['qno'] <= 65:
        txt = q['question_text'][:150].replace('\n',' ')
        print(f"{q['id']}: {txt}")
