# ResearchPaperlookup

A comprehensive tool for searching, analyzing, and downloading research papers from arXiv with an intuitive web interface and similarity-based discovery.

## Features

- **Smart Search**: Use keywords, boolean logic, and arXiv category filters
- **Interactive Selection**: Browse summaries and select only the papers you want
- **Find Similar Papers**: Enter any arXiv paper URL/ID to discover related research
- **Batch Download**: Save metadata as JSON and download PDFs for selected papers
- **Category Browser**: Easy-to-use dropdown with all arXiv categories and descriptions
- **Date Filtering**: Restrict searches by publication date range
- **Wide Layout**: Full-width tables with expandable summaries for easy review
- **Clickable Links**: Direct PDF access with hyperlinks

## Project Structure

```
ResearchPaperlookup/
├── researchersstudio/          # Main Python application
│   └── streamlit_app.py       # Web UI for arXiv search and discovery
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

## Using the App

### Search Papers Tab

1. **Enter Keywords**: Use quotes for exact phrases, combine with AND/OR
2. **Select Categories**: Choose from Computer Science, Mathematics, Physics, etc.
3. **Set Options**: Configure max results, sort order, date filters
4. **Search**: Click "Search & Download" to find papers
5. **Review Results**: Browse the table with full summaries
6. **Select Papers**: Choose which papers to download using the multiselect
7. **Download**: Metadata saved as JSON, PDFs downloaded to local folders

### Find Similar Papers Tab

1. **Enter Paper URL/ID**: Paste arXiv URL (e.g., `https://arxiv.org/abs/2301.12345`) or just ID (`2301.12345`)
2. **Review Original**: See the paper details and extracted keywords
3. **Browse Similar**: Review automatically found related papers
4. **Select & Download**: Choose which similar papers to save

## Example Searches

### Keyword Search Examples
- `"machine learning" AND cybersecurity`
- `"AI-generated malware" OR "malware generation"`
- `"deep learning" AND (NLP OR "natural language")`

### Similar Paper Discovery
- Enter: `2301.12345` or `https://arxiv.org/abs/2301.12345`
- App extracts keywords from title/summary
- Finds papers with similar content and categories
- Perfect for literature reviews and research discovery

## Categories

The app includes all major arXiv categories with clear descriptions:
- **cs.CR** - Computer Science - Cryptography and Security
- **cs.AI** - Computer Science - Artificial Intelligence  
- **cs.LG** - Computer Science - Machine Learning
- **cs.SE** - Computer Science - Software Engineering
- **cs.CY** - Computer Science - Computers and Society
- **cs.NI** - Computer Science - Networking and Internet Architecture
- And 40+ more categories across CS, Math, Physics, and Engineering...

## Output Structure

```
arxiv_output/
├── metadata/
│   ├── metadata_20250914-143022.json          # Regular search results
│   └── similar_papers_metadata_20250914-143155.json  # Similar paper results
└── pdfs/
    ├── 2301.12345 - Paper Title Here.pdf
    └── 2302.67890 - Another Paper Title.pdf
```

## Key Features

### Smart Interface
- **Two-tab design**: Separate interfaces for search and similarity discovery
- **Full-width tables**: Maximum space for reading summaries
- **Expandable content**: No more truncated text
- **Clickable PDF links**: Direct access to papers

### Intelligent Discovery
- **Keyword extraction**: Automatically finds relevant terms from papers
- **Category matching**: Uses paper categories for better relevance
- **Stop word filtering**: Removes common words for better results
- **Relevance sorting**: Most similar papers shown first

### Professional Output
- **Timestamped files**: Never overwrite previous searches
- **Structured JSON**: Machine-readable metadata for further analysis
- **Clean filenames**: Sanitized for cross-platform compatibility
- **Separate folders**: Organized by search type

## Troubleshooting

**Command not recognized errors:**
- Use `python -m pip` instead of `pip`
- Use `python -m streamlit` instead of `streamlit`

**Virtual environment issues:**
- Make sure `.venv` is activated before running commands
- Restart VS Code if PATH issues persist

**App not loading:**
- Check that all dependencies are installed
- Ensure virtual environment is activated
- Try restarting the Streamlit server

## Requirements

- Python 3.7+
- Internet connection for arXiv access
- Modern web browser
- ~50MB disk space for dependencies

## Dependencies

See `requirements.txt` for full list:
- **streamlit** - Web interface framework
- **arxiv** - arXiv API client
- **pandas** - Data manipulation (auto-installed with streamlit)

## Use Cases

1. **Literature Review**: Find papers by keywords, then discover similar research
2. **Research Discovery**: Start with one interesting paper, find the whole research area
3. **Competitive Analysis**: Track related work in your field
4. **Citation Building**: Gather comprehensive reference lists
5. **Trend Analysis**: Download bulk papers for meta-analysis
