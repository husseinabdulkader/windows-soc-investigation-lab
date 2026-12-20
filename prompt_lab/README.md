# Bilingual phishing prompt lab

Compare a short classification prompt with explicit decision rules on eight fictional English and Arabic messages. Includes a misleading instruction, a security reminder and requests with missing context.

From the repository root, use Python 3.11+ and a UTF-8 terminal.

```sh
python -X utf8 -m prompt_lab.benchmark --prompt baseline
python -X utf8 -m prompt_lab.benchmark --prompt guided
python -m prompt_lab.benchmark --score prompt_lab/example.json
```

For a comparison, give each prompt to the same model in a fresh session at the same settings. Save each raw JSON array separately and score each file. Record model version, date, exact matches and missed suspicious cases. Inspect disagreements before revising the prompt.

The hand-written example deliberately misses D and scores 7/8. Exact matches require both the label and signal. Duplicate or missing IDs invalidate the run. The small fixture demonstrates evaluation mechanics and cannot establish real-world accuracy. No model or network access is required to test the scorer.
