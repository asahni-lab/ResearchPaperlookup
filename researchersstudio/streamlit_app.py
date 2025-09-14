import streamlit as st
from pathlib import Path
from datetime import datetime, date
import arxiv
import json
import re
from typing import List, Dict, Any

# ---------- Utilities ----------
def sanitize_filename(name: str, maxlen: int = 120) -> str:
    name = re.sub(r"[\\/:*?\"<>|\n\r\t]", " ", name).strip()
    name = re.sub(r"\s+", " ", name)
    return name[:maxlen].rstrip()

def build_query(query: str, categories: List[str]) -> str:
    q = f"({query.strip()})" if query.strip() else ""
    cats = [c.strip() for c in categories if c.strip()]
    if cats:
        cat_clause = " OR ".join(f"cat:{c}" for c in cats)
        q = f"{q} AND ({cat_clause})" if q else f"({cat_clause})"
    return q

def to_serializable(result: arxiv.Result) -> Dict[str, Any]:
    authors = [a.name for a in result.authors]
    return {
        "entry_id": result.entry_id,
        "short_id": result.get_short_id() if hasattr(result, "get_short_id") else None,
        "title": result.title.strip(),
        "authors": authors,
        "published": result.published.isoformat() if result.published else None,
        "updated": result.updated.isoformat() if result.updated else None,
        "summary": result.summary.strip(),
        "primary_category": result.primary_category,
        "categories": list(result.categories) if result.categories else [],
        "comment": result.comment,
        "journal_ref": result.journal_ref,
        "doi": result.doi,
        "pdf_url": result.pdf_url,
        "links": [l.href for l in result.links] if result.links else [],
    }

# ---------- Streamlit UI ----------

# --- App Title and Config ---
st.set_page_config(page_title="arXiv Research Paper Look Up", page_icon="📄", layout="centered")
st.title("📄 arXiv Research Paper Look Up")


# --- How it Works & Search Logic ---
with st.expander("How it works", expanded=False):
    st.markdown("""
    **How to use the arXiv Research Paper Look Up app:**
    
    - **Keywords:** Enter one or more keywords or phrases. Use quotes for exact phrases. Combine with `AND`, `OR`, and parentheses for advanced logic. Example: `"deep learning" AND (NLP OR vision)`
    - **Categories:** Optionally, specify arXiv categories (e.g., `cs.CR cs.AI`). This will restrict results to those categories. Leave blank to search all categories.
    - **Date Range:** Optionally, filter by published date range.
    - **Other Options:** Set max results, sort order, and whether to download PDFs.
    - Click **Search & Download** to fetch results. Metadata is saved as JSON, and PDFs are downloaded if selected.
    
    **Search Query Logic:**
    - The app builds a query string for arXiv using your keywords and categories.
    - If both are provided, it combines them with `AND` (e.g., `(keywords) AND (cat:cs.CR OR cat:cs.AI)`).
    - The search is case-insensitive and supports advanced boolean logic.
    - Results are further filtered by date if you enable the date filter.
    """)


# --- Search Query Input ---
default_query = '"AI-generated malware" OR "malware generation" OR "Malgen" AND (evasion OR obfuscation)'
query = st.text_input(
    "Keywords / Search Query",
    value=default_query,
    help="Enter keywords or phrases. Use quotes for exact phrases. Combine with AND, OR, and parentheses for advanced logic."
)

# Category options with descriptions
category_options = {
    # Computer Science - Security & Related
    "cs.CR": "cs.CR - Computer Science - Cryptography and Security",
    "cs.CY": "cs.CY - Computer Science - Computers and Society", 
    "cs.NI": "cs.NI - Computer Science - Networking and Internet Architecture",
    "cs.SY": "cs.SY - Computer Science - Systems and Control",
    
    # Computer Science - AI & ML
    "cs.AI": "cs.AI - Computer Science - Artificial Intelligence", 
    "cs.LG": "cs.LG - Computer Science - Machine Learning",
    "cs.CV": "cs.CV - Computer Science - Computer Vision and Pattern Recognition",
    "cs.CL": "cs.CL - Computer Science - Computation and Language (NLP)",
    "cs.IR": "cs.IR - Computer Science - Information Retrieval",
    "cs.RO": "cs.RO - Computer Science - Robotics",
    
    # Computer Science - Systems & Software
    "cs.SE": "cs.SE - Computer Science - Software Engineering",
    "cs.OS": "cs.OS - Computer Science - Operating Systems",
    "cs.PL": "cs.PL - Computer Science - Programming Languages",
    "cs.DC": "cs.DC - Computer Science - Distributed, Parallel, and Cluster Computing",
    "cs.AR": "cs.AR - Computer Science - Hardware Architecture",
    "cs.PF": "cs.PF - Computer Science - Performance",
    
    # Computer Science - Theory & Algorithms
    "cs.DS": "cs.DS - Computer Science - Data Structures and Algorithms",
    "cs.CC": "cs.CC - Computer Science - Computational Complexity",
    "cs.DM": "cs.DM - Computer Science - Discrete Mathematics",
    "cs.IT": "cs.IT - Computer Science - Information Theory",
    "cs.FL": "cs.FL - Computer Science - Formal Languages and Automata Theory",
    
    # Computer Science - Other
    "cs.DB": "cs.DB - Computer Science - Databases",
    "cs.HC": "cs.HC - Computer Science - Human-Computer Interaction",
    "cs.GT": "cs.GT - Computer Science - Computer Science and Game Theory",
    "cs.CE": "cs.CE - Computer Science - Computational Engineering, Finance, and Science",
    "cs.ET": "cs.ET - Computer Science - Emerging Technologies",
    "cs.MM": "cs.MM - Computer Science - Multimedia",
    "cs.MS": "cs.MS - Computer Science - Mathematical Software",
    "cs.NA": "cs.NA - Computer Science - Numerical Analysis",
    "cs.SC": "cs.SC - Computer Science - Symbolic Computation",
    
    # Statistics
    "stat.ML": "stat.ML - Statistics - Machine Learning",
    "stat.AP": "stat.AP - Statistics - Applications", 
    "stat.CO": "stat.CO - Statistics - Computation",
    "stat.ME": "stat.ME - Statistics - Methodology",
    "stat.TH": "stat.TH - Statistics - Theory",
    
    # Mathematics
    "math.ST": "math.ST - Mathematics - Statistics Theory",
    "math.PR": "math.PR - Mathematics - Probability",
    "math.CO": "math.CO - Mathematics - Combinatorics",
    "math.NT": "math.NT - Mathematics - Number Theory",
    "math.IT": "math.IT - Mathematics - Information Theory",
    "math.OC": "math.OC - Mathematics - Optimization and Control",
    
    # Physics
    "quant-ph": "quant-ph - Quantum Physics",
    "cond-mat": "cond-mat - Condensed Matter",
    "physics.data-an": "physics.data-an - Physics - Data Analysis, Statistics and Probability",
    
    # Electrical Engineering
    "eess.IV": "eess.IV - Electrical Engineering - Image and Video Processing",
    "eess.SP": "eess.SP - Electrical Engineering - Signal Processing",
    "eess.SY": "eess.SY - Electrical Engineering - Systems and Control",
    "eess.AS": "eess.AS - Electrical Engineering - Audio and Speech Processing"
}

selected_categories = st.multiselect(
    "Select arXiv Categories (optional)",
    options=list(category_options.keys()),
    default=["cs.CR", "cs.AI"],
    format_func=lambda x: category_options[x],
    help="Select one or more categories to restrict your search. Leave empty to search all categories."
)
categories = selected_categories

col1, col2 = st.columns(2)
with col1:
    max_results = st.slider("Max results", min_value=1, max_value=50, value=10, step=1)
    sort_by = st.selectbox("Sort by", ["submittedDate", "relevance", "lastUpdatedDate"], index=0)
with col2:
    sort_order = st.selectbox("Sort order", ["descending", "ascending"], index=0)
    download_pdfs = st.checkbox("Also download PDFs", value=True)

with st.expander("Optional: Filter by published date range", expanded=False):
    filter_dates = st.checkbox("Enable date filter", value=False)
    c1, c2 = st.columns(2)
    with c1:
        start_date = st.date_input("Start date", value=date(2018, 1, 1))
    with c2:
        end_date = st.date_input("End date", value=date.today())

out_dir = Path(st.text_input("Output directory", value="arxiv_output")).expanduser()
meta_dir = out_dir / "metadata"
pdf_dir = out_dir / "pdfs"

if st.button("Search & Download"):
    out_dir.mkdir(parents=True, exist_ok=True)
    meta_dir.mkdir(parents=True, exist_ok=True)
    if download_pdfs:
        pdf_dir.mkdir(parents=True, exist_ok=True)

    sort_map = {
        "relevance": arxiv.SortCriterion.Relevance,
        "lastUpdatedDate": arxiv.SortCriterion.LastUpdatedDate,
        "submittedDate": arxiv.SortCriterion.SubmittedDate,
    }
    order_map = {"ascending": arxiv.SortOrder.Ascending, "descending": arxiv.SortOrder.Descending}

    q = build_query(query, categories)
    if not q:
        st.error("Please enter a query and/or categories.")
        st.stop()

    client = arxiv.Client(page_size=25, delay_seconds=3, num_retries=3)
    search = arxiv.Search(
        query=q,
        max_results=max_results,
        sort_by=sort_map[sort_by],
        sort_order=order_map[sort_order],
    )

    with st.spinner("Searching arXiv..."):
        results = list(client.results(search))

    # Optional date filter by 'published'
    if filter_dates:
        results = [
            r for r in results
            if (r.published and start_date <= r.published.date() <= end_date)
        ]

    if not results:
        st.warning("No results found for the given criteria.")
        st.stop()

    # Prepare preview with summary for selection
    import pandas as pd
    records = [to_serializable(r) for r in results]
    preview = []
    for i, rec in enumerate(records):
        preview.append({
            "Index": i,
            "Title": rec["title"],
            "Published": rec["published"],
            "Primary Cat": rec["primary_category"],
            "Summary": rec["summary"],
            "PDF": f'<a href="{rec["pdf_url"]}" target="_blank">PDF Link</a>' if rec["pdf_url"] else ""
        })
    df_preview = pd.DataFrame(preview)
    st.markdown("**Select the papers you want to review and download:**")
    selected_indices = st.multiselect(
        "Select by index (see table below)",
        options=df_preview["Index"].tolist(),
        format_func=lambda x: f"{x}: {df_preview.loc[df_preview['Index']==x, 'Title'].values[0][:60]}..."
    )
    
    # Display table with wider layout and full summaries
    st.markdown("### Papers Found:")
    st.dataframe(
        df_preview.drop(columns=["Index"]), 
        use_container_width=True,
        height=600,
        column_config={
            "Title": st.column_config.TextColumn("Title", width="medium"),
            "Published": st.column_config.TextColumn("Published", width="small"),
            "Primary Cat": st.column_config.TextColumn("Category", width="small"),
            "Summary": st.column_config.TextColumn("Summary", width="large"),
            "PDF": st.column_config.LinkColumn("PDF Link", width="small")
        }
    )

    if selected_indices:
        selected_records = [records[i] for i in selected_indices]
        selected_results = [results[i] for i in selected_indices]

        # Save metadata JSON for selected
        ts = datetime.now().strftime("%Y%m%d-%H%M%S")
        json_path = meta_dir / f"metadata_{ts}.json"
        with json_path.open("w", encoding="utf-8") as f:
            json.dump(selected_records, f, ensure_ascii=False, indent=2)

        # Download PDFs (optional)
        if download_pdfs:
            for idx, r in enumerate(selected_results, 1):
                title = sanitize_filename(r.title)
                short_id = r.get_short_id() if hasattr(r, "get_short_id") else None
                base = f"{short_id} - {title}" if short_id else title
                filename = f"{base}.pdf"
                try:
                    with st.spinner(f"[{idx}/{len(selected_results)}] Downloading {filename}"):
                        r.download_pdf(dirpath=str(pdf_dir), filename=filename)
                except Exception as e:
                    st.warning(f"Failed to download {filename}: {e}")

        st.success(f"Done. Saved metadata JSON to: `{json_path.resolve()}`")
        if download_pdfs:
            st.info(f"PDFs saved in: `{pdf_dir.resolve()}`")
    else:
        st.info("Select at least one paper to save metadata or download PDFs.")
