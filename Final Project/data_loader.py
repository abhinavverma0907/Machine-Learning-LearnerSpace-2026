import os
import glob
from typing import List, Dict

import pdfplumber
from bs4 import BeautifulSoup
import requests
from tqdm import tqdm


def load_pdf(file_path: str) -> Dict:
    """
    Extract text from a PDF file.

    Args:
        file_path: Path to the PDF file.

    Returns:
        Dict with 'source' (filename) and 'content' (extracted text).
    """
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return {
        "source": os.path.basename(file_path),
        "content": text.strip(),
    }


def load_text_file(file_path: str) -> Dict:
    """
    Load a plain text or markdown file.

    Args:
        file_path: Path to the text file.

    Returns:
        Dict with 'source' and 'content'.
    """
    with open(file_path, "r", encoding="utf-8") as f:
        content = f.read()
    return {
        "source": os.path.basename(file_path),
        "content": content.strip(),
    }


def scrape_webpage(url: str) -> Dict:
    """
    Scrape and extract main text content from a webpage.

    Args:
        url: The URL to scrape.

    Returns:
        Dict with 'source' (URL) and 'content' (extracted text).
    """
    response = requests.get(url, timeout=15)
    response.raise_for_status()
    soup = BeautifulSoup(response.text, "html.parser")

    # Remove script and style elements
    for tag in soup(["script", "style", "nav", "footer", "header"]):
        tag.decompose()

    text = soup.get_text(separator="\n", strip=True)
    return {
        "source": url,
        "content": text,
    }


def load_all_documents(data_dir: str, urls: List[str] = None) -> List[Dict]:
    """
    Load all documents from a directory (PDFs + text files) and optional URLs.

    Args:
        data_dir: Path to the directory containing raw documents.
        urls: Optional list of URLs to scrape.

    Returns:
        List of dicts, each with 'source' and 'content'.
    """
    documents = []

    # ── Load PDFs ────────────────────────────────────────────────────────
    pdf_files = glob.glob(os.path.join(data_dir, "*.pdf"))
    for pdf_path in tqdm(pdf_files, desc="Loading PDFs"):
        try:
            doc = load_pdf(pdf_path)
            if doc["content"]:
                documents.append(doc)
        except Exception as e:
            print(f"  [WARNING] Failed to load {pdf_path}: {e}")

    # ── Load text/markdown files ─────────────────────────────────────────
    text_patterns = ["*.txt", "*.md"]
    for pattern in text_patterns:
        text_files = glob.glob(os.path.join(data_dir, pattern))
        for text_path in tqdm(text_files, desc=f"Loading {pattern} files"):
            try:
                doc = load_text_file(text_path)
                if doc["content"]:
                    documents.append(doc)
            except Exception as e:
                print(f"  [WARNING] Failed to load {text_path}: {e}")

    # ── Scrape URLs ──────────────────────────────────────────────────────
    if urls:
        for url in tqdm(urls, desc="Scraping web pages"):
            try:
                doc = scrape_webpage(url)
                if doc["content"]:
                    documents.append(doc)
            except Exception as e:
                print(f"  [WARNING] Failed to scrape {url}: {e}")

    print(f"\n[SUCCESS] Loaded {len(documents)} documents total.")
    return documents
