# PhishGuard

**An explainable URL-risk checker that surfaces common phishing indicators without visiting the submitted URL.**

PhishGuard is a small defensive-security project. It evaluates URL structure using transparent heuristics and explains which signals contributed to the score, helping users practise safer link inspection.

![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![Flask](https://img.shields.io/badge/Flask-3.x-black)
![Tests](https://github.com/anshita27789/PhishGuard/actions/workflows/tests.yml/badge.svg)
![License](https://img.shields.io/badge/License-MIT-green)

## Features

- Checks HTTPS usage and IP-address hostnames.
- Flags punycode, URL shorteners, long URLs and excessive subdomains.
- Identifies suspicious account/verification language and brand-like terms in hostnames.
- Produces a bounded 0–100 heuristic score with human-readable reasons.
- Runs locally and does **not** open, crawl, download, or submit the URL to an external service.

## Quick start

**Requirements:** Python 3.11 or newer.

```bash
git clone https://github.com/anshita27789/PhishGuard.git
cd PhishGuard

python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate

pip install -r requirements.txt
python app.py
```

Open [http://127.0.0.1:5001](http://127.0.0.1:5001).

## How scoring works

Each configured indicator contributes a weighted number of points. The total is capped at 100 and grouped into three display bands:

| Score | Display |
| --- | --- |
| 0–29 | Lower risk signals |
| 30–59 | Caution — review manually |
| 60–100 | High-risk indicators |

The result includes the specific signals that contributed to the score. This makes the decision easier to inspect than an unexplained binary verdict.

## Important limitations

- This is a heuristic learning tool, **not** a reputation service, malware scanner, or guarantee that a link is safe or malicious.
- A low score does not mean a URL is trustworthy; new phishing campaigns can evade simple rules.
- The tool does not resolve DNS, follow redirects, inspect page content, or contact the submitted host.
- Avoid entering private, tokenised, or otherwise sensitive URLs into shared demonstrations.

## Tests

```bash
python -m unittest -v
```

GitHub Actions runs the unit tests on pushes and pull requests.

## Project structure

```text
PhishGuard/
├── .github/workflows/tests.yml
├── app.py
├── requirements.txt
├── test_app.py
├── SECURITY.md
└── README.md
```

## Roadmap

- Add a configurable scoring profile with documented weights.
- Add additional unit tests for malformed URLs, internationalised domains and edge cases.
- Add a downloadable local analysis report.
- Add a clear false-positive / false-negative evaluation set.

## Author

**Anshita Nautiyal** · [GitHub](https://github.com/anshita27789)
