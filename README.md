# News Scraper

A simple Python script that scrapes top headlines from BBC News using `requests` and `BeautifulSoup`.

## How it works
- Fetches HTML from BBC News.
- Parses the HTML to find `<h2>` elements.
- Extracts text and saves it into `headlines.txt`.

## Requirements
Install dependencies before running the script:
```bash
pip install requests beautifulsoup4
```

## Run
```bash
python scraper.py
```

## Output
Headlines are saved in `headlines.txt`.
