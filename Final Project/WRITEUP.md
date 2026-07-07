# IIT Bombay Insti-Assist: Project Write-Up

## 1. Chosen Scope

**Scope:** Academic Regulations & Disciplinary Guidelines (Academic Assistant)

**Why this scope:**
IIT Bombay's academic regulations, course guidelines, and disciplinary rules are distributed across multiple dense, multi-page PDFs (such as the Undergraduate Rulebook or Disciplinary action documents). Students often struggle to find specific rules regarding attendance requirements, grading schemes, medal criteria, or disciplinary penalties quickly. A Retrieval-Augmented Generation (RAG) assistant is the ideal solution: it centralizes these documents and provides immediate, accurate, and grounded answers, reducing search friction and preventing hallucinated guidelines.

---

## 2. Data Sources Used

We ingested 5 official IIT Bombay administrative and academic PDFs:

| # | Document | Type | Description |
|---|----------|------|-------------|
| 1 | `ugrulebook.pdf` | PDF | Comprehensive Undergraduate Rulebook covering academic programs, registration rules, curriculum requirements, grading systems, and performance requirements. |
| 2 | `Academic_Calendar_2026-27_FINAL.pdf` | PDF | Official academic schedule detailing semesters, registration periods, mid-sem/end-sem exams, and recess dates for the 2026-27 academic year. |
| 3 | `RulesforAwardofMedalsandAcademicprizesforUGandPG.pdf` | PDF | Institutional rules, eligibility criteria, and CGPA thresholds for receiving institute medals (President’s Medal, Institute Gold/Silver Medals) and prizes. |
| 4 | `procedures201521July.pdf` | PDF | Official procedural guidelines explaining how student disciplinary committees investigate, report, and adjudicate cases of misconduct. |
| 5 | `punishments201521July.pdf` | PDF | Officially defined penalties corresponding to different categories of academic dishonesty, hostel violations, and general misconduct. |

---

## 3. Chunking Strategy

**Method:** Fixed-Size Sliding Window with Sentence-Boundary Snapping

**Parameters:**
- **Chunk Size:** 500 characters
- **Chunk Overlap:** 50 characters
- **Splitting Anchor:** Snapping to the nearest sentence termination mark (`.`, `?`, `!`) within the boundary window.

**Why this strategy:**
1. **Context Continuity:** An overlap of 50 characters prevents information (like formulas, rule numbers, or dates) from being cut off or isolated at chunk boundaries.
2. **Semantic Integrity:** Standard splitters break text strictly by character count, causing chunks to start or end mid-sentence. Snapping to the closest punctuation mark ensures that the retrieved chunks are grammatically coherent and present a complete statement for the LLM to ground its generation.
3. **Retrieval Granularity:** A 500-character window (approx. 70-100 words) provides enough detail to answer specific regulations without polluting the LLM's context window with irrelevant surrounding text.

---

## 4. Known Limitations & Future Improvements

### Known Limitations:
1. **Tabular Formatting Losses:** PDF data loaded via standard plain-text extraction (`pdfplumber`) loses table structures. The academic calendar timeline and disciplinary punishment matrices are stored as grids, which get flattened, occasionally making it hard for the model to associate specific dates/offenses with their corresponding headers.
2. **Exact Keyword Matching:** Since retrieval uses dense vectors (`all-MiniLM-L6-v2`), search relies heavily on semantic meaning. However, academic rulebooks use specific code labels (e.g., "Rule 5.3.1"). Semantic search sometimes misses exact rule lookups when standard keywords are absent.
3. **Independent Sessions:** The system processes each question in isolation. It lacks conversation memory, so students cannot ask follow-up questions referencing previous answers.

### Future Improvements with More Time:
1. **Hybrid Search System:** Integrate a lexical search engine (like BM25) alongside the dense vector store (FAISS). A hybrid system combining BM25 keyword matching and vector semantic mapping yields superior results for looking up specific rules and codes.
2. **Table-Aware Parser:** Implement table extraction layouts (like `LayoutParser` or markdown grid conversion) to properly structure calendars and rule tables before chunking.
3. **Conversational Memory:** Add a sliding context memory window storing the last 3-4 turns to allow interactive follow-up clarification questions.
4. **Parent-Child Chunking (Hierarchical RAG):** Segment files into very small chunks (e.g., 200 characters) for high-accuracy vector search, but retrieve and feed the larger parent section (e.g., 1000 characters) to the LLM to provide richer context for generation.
