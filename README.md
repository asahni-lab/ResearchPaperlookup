# ResearchPaperlookup

A comprehensive tool for searching, analyzing, and downloading research papers from arXiv with an intuitive web interface.

## Features

- **Smart Search**: Use keywords, boolean logic, and arXiv category filters
- **Interactive Selection**: Browse summaries and select only the papers you want
- **Batch Download**: Save metadata as JSON and download PDFs for selected papers
- **Category Browser**: Easy-to-use dropdown with all arXiv categories and descriptions
- **Date Filtering**: Restrict searches by publication date range

## Project Structure

```
ResearchPaperlookup/
├── researchersstudio/          # Main Python application
│   └── streamlit_app.py       # Web UI for arXiv search and download
├── arxiv-ui/                  # Additional UI components
├── tests/                     # Test files
├── requirements.txt           # Python dependencies
├── README.md                  # This file
└── .venv/                     # Virtual environment (not in git)
```

## Quick Start

### 1. Setup Environment

```powershell
# Clone or navigate to the project directory
cd C:\VC\ResearchPaperlookup

# Create virtual environment
python -m venv .venv

# Activate virtual environment
.\.venv\Scripts\Activate.ps1

# Install dependencies
python -m pip install -r requirements.txt
```

### 2. Run the Application

```powershell
# Make sure virtual environment is activated
python -m streamlit run researchersstudio/streamlit_app.py
```

The app will open in your browser (usually at `http://localhost:8501`).

### 3. Using the App

1. **Enter Keywords**: Use quotes for exact phrases, combine with AND/OR
2. **Select Categories**: Choose from Computer Science, Mathematics, Physics, etc.
3. **Set Options**: Configure max results, sort order, date filters
4. **Search**: Click "Search & Download" to find papers
5. **Review Results**: Browse the table with full summaries
6. **Select Papers**: Choose which papers to download using the multiselect
7. **Download**: Metadata saved as JSON, PDFs downloaded to local folders

## Example Searches

- `"machine learning" AND cybersecurity`
- `"AI-generated malware" OR "malware generation"`
- `"deep learning" AND (NLP OR "natural language")`

## Categories

The app includes all major arXiv categories:
- **cs.CR** - Cryptography and Security
- **cs.AI** - Artificial Intelligence  
- **cs.LG** - Machine Learning
- **cs.SE** - Software Engineering
- And many more...

## Output

- **Metadata**: JSON files saved to `arxiv_output/metadata/`
- **PDFs**: Downloaded to `arxiv_output/pdfs/`
- **Logs**: Execution details in console and files

## Troubleshooting

**Command not recognized errors:**
- Use `python -m pip` instead of `pip`
- Use `python -m streamlit` instead of `streamlit`

**Virtual environment issues:**
- Make sure `.venv` is activated before running commands
- Restart VS Code if PATH issues persist

## Requirements

- Python 3.7+
- Internet connection for arXiv access
- Modern web browser

## Dependencies

See `requirements.txt` for full list:
- streamlit
- arxiv
- pandas (auto-installed with streamlit)
