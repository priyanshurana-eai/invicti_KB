# Invicti Blog to RAG Pipeline

This project automates the extraction of security insights from the Invicti Web Security Blog and formats them into standardized, actionable Markdown generalized reports.

## Overview

The pipeline consists of two primary extraction scripts and a structured set of output directories to securely sandbox and process the data:
1. **`scraper.py`**: Extracts the most recent 100 blog posts using the Invicti RSS feed.
2. **`historical_scraper.py`**: Bypasses RSS limitations using HTML pagination crawling to access older blog posts (2013–2025).

Both scripts automatically inject the raw blog content into a specialized `prompt` template designed to force an LLM to extract the root-cause vulnerability logic, detection steps, and generalization patterns.

## Project Structure

```text
invicti/
│
├── scripts/
│   ├── scraper.py                 # RSS-based scraper (Recent 100 posts)
│   └── historical_scraper.py      # Pagination-based scraper (Pre-2025 posts)
├── prompt                         # LLM prompt template for vulnerability analysis
│
├── reports/                       # Raw text dumps from scraper.py
├── prompts_to_run/                # Injected prompts ready for LLM processing (scraper.py)
├── knowledge_base/                # Finalized Markdown reports from scraper.py
│
├── historical_reports/            # Raw text dumps from historical_scraper.py
├── historical_prompts_to_run/     # Injected prompts ready for LLM processing (historical)
└── historical_knowledge_base/     # Finalized Markdown reports from historical_scraper.py
```

## Usage

### 1. Recent Post Scraper (`scraper.py`)
Extracts the latest articles via the RSS feed.

```bash
python3 scripts/scraper.py --all-time
python3 scripts/scraper.py --start-date 2025-10-01 --end-date 2026-05-01
```

### 2. Historical Scraper (`historical_scraper.py`)
Used for deep-diving into older archives. Includes intelligent deduplication to prevent re-downloading articles that exist in either `reports/` or `historical_reports/`. It also includes randomized delays to prevent rate-limiting.

**Crawl by Page Range:**
```bash
python3 scripts/historical_scraper.py --start-page 13 --end-page 20
```

**Crawl by Date Boundary:**
```bash
python3 scripts/historical_scraper.py --start-date 2023-01-01 --end-date 2024-12-31
```

## The Scraper Workflow

The data extraction and report generation process follows a strict 4-step pipeline:

```mermaid
graph TD
    Blog[Invicti Web Security Blog] -->|scripts/scraper.py| Recent(Recent RSS Posts)
    Blog -->|scripts/historical_scraper.py| Archive(Archival HTML Posts)
    
    Recent --> ReportsFolder{reports/}
    Archive --> HistReportsFolder{historical_reports/}
    
    ReportsFolder -->|Prompt Injection| PromptsFolder[prompts_to_run/]
    HistReportsFolder -->|Prompt Injection| HistPromptsFolder[historical_prompts_to_run/]
    
    PromptsFolder -->|LLM Processing| KB(knowledge_base/ Generalized Reports)
    HistPromptsFolder -->|LLM Processing| HistKB(historical_knowledge_base/ Generalized Reports)
```

### Step-by-Step Operations:
1. **Extraction**: Run either `scripts/scraper.py` (for recent posts) or `scripts/historical_scraper.py` (for older posts). The python scripts will cleanly extract the article body while stripping out navigation, headers, and ads. The raw, untouched blog text is saved directly to the `reports/` folder.
2. **Prompt Injection**: The scripts automatically embed the extracted text into the structured `prompt` file. This creates ready-to-execute `.txt` files containing both the system instructions and the blog payload, which are saved to the `prompts_to_run/` folder.
3. **Generalized Report Generation**: You run the `.txt` files from `prompts_to_run` through an LLM (like Gemini or Claude). The LLM reads the instructions, analyzes the vulnerability, and outputs a standardized, generalized Markdown report.
4. **Storage**: The final generalized Markdown files are saved in the `knowledge_base/` directories for easy reading and analysis.
