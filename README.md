# SEO Website Auditor

A lightweight Python command-line tool that audits a web page against 12 SEO checks, calculates a **0–100** score, and optionally exports a structured JSON report.

## Features

- **10 On-Page HTML Checks:**
  1. **Title tag** (ideal length: 30–60 characters)
  2. **Meta description** (ideal length: 70–160 characters)
  3. **H1 heading** (checks for exactly one `<h1>`)
  4. **Image alt text** (flags images missing `alt` attributes)
  5. **Canonical tag** (`<link rel="canonical">`)
  6. **Indexability** (detects `<meta name="robots" content="noindex">`)
  7. **Mobile viewport** (`<meta name="viewport">`)
  8. **HTTPS** (verifies the page is served over HTTPS)
  9. **Load time** (flags responses taking 2.0s or longer)
  10. **Content length** (checks for 300+ words)
- **2 Site-Root Checks:**
  11. `robots.txt` availability
  12. `sitemap.xml` availability
- **0–100 Weighted Score** and optional **JSON report export** (`--json`)

## Installation

```bash
git clone https://github.com/abhanshgg/SEO-website-auditor.git
cd SEO-website-auditor
pip install -r requirements.txt
```

## Usage

Run an audit on any URL:

```bash
python seo_auditor.py https://example.com
```

Export the audit results to JSON:

```bash
python seo_auditor.py https://example.com --json report.json
```

## Running Tests

```bash
pip install pytest
pytest -v
```
