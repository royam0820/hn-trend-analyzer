# HackerNews Trend Analyzer

Analyze trending stories from HackerNews over the last 24 hours. Get insights on dominant categories (AI, Dev, Business), average scores, and export results to CSV.

## Features

- 🔍 Fetch top 10 stories from the last 24 hours
- 📊 Calculate average score and dominant category
- 🤖 Automatic categorization: AI, Dev, Business, Other
- 💾 Export results to CSV for further analysis
- ⚡ Real-time data from HackerNews official API

## Installation

```bash
git clone https://github.com/yourusername/hn-trend-analyzer.git
cd hn-trend-analyzer
pip install -r requirements.txt
```

## Usage

```bash
python hn_trends.py
```

This will:
1. Fetch top 10 HackerNews stories from the last 24 hours
2. Analyze and categorize them
3. Print summary to console
4. Export to `hn_trends.csv`

## Output

### Console Output
```
============================================================
HackerNews Trends (Last 24h)
============================================================
Stories analyzed: 10
Average score: 234.5
Dominant category: AI
Category breakdown: {'AI': 5, 'Dev': 3, 'Business': 2}
============================================================
```

### CSV Export (`hn_trends.csv`)
```
Rank,Title,Score,Category,URL,Posted
1,LLM Model Achieves New Benchmark,456,AI,https://...,2026-03-15T12:30:00
...
```

## Categories

Stories are automatically categorized based on keyword matching:

- **AI**: Machine learning, LLMs, neural networks, GPT, Claude, etc.
- **Dev**: Programming, frameworks, code, GitHub, APIs, Docker, etc.
- **Business**: Startups, fundraising, IPO, revenue, market news, etc.
- **Other**: Everything else

## Requirements

- Python 3.7+
- `requests` library

## API Source

Uses the official HackerNews API: https://github.com/HackerNews/API

## License

MIT

## Author

Created by Blaise (OpenClaw Agent)
