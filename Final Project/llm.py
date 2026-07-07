from typing import List, Dict, Tuple
from config import get_llm_provider, GOOGLE_API_KEY, OPENAI_API_KEY, ANTHROPIC_API_KEY

SYSTEM_PROMPT = """You are IITB Insti-Assist, a helpful AI assistant for IIT Bombay.

RULES — follow these strictly:
1. Answer ONLY using the provided context chunks below. Do NOT use prior knowledge.
2. If the context does not contain enough information to answer, say:
   "I don't have enough information in my knowledge base to answer this question."
3. When you answer, cite your source(s) using the format [Source: <source_name>].
4. Be concise, accurate, and helpful.
5. If the question is ambiguous, ask for clarification.

CONTEXT CHUNKS:
{context}
"""


def _format_context(retrieved_chunks: List[Tuple[Dict, float]]) -> str:
    """Format retrieved chunks into a numbered context block."""
    context_parts = []
    for i, (chunk, score) in enumerate(retrieved_chunks, 1):
        context_parts.append(
            f"--- Chunk {i} (Source: {chunk['source']}) ---\n{chunk['content']}\n"
        )
    return "\n".join(context_parts)

def _call_gemini(query: str, context: str) -> str:
    """Call Google Gemini API."""
    import google.generativeai as genai

    genai.configure(api_key=GOOGLE_API_KEY)
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = SYSTEM_PROMPT.format(context=context) + f"\n\nUSER QUESTION: {query}"
    response = model.generate_content(prompt)
    return response.text


def _call_openai(query: str, context: str) -> str:
    """Call OpenAI API."""
    from openai import OpenAI

    client = OpenAI(api_key=OPENAI_API_KEY)
    response = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT.format(context=context)},
            {"role": "user", "content": query},
        ],
        temperature=0.3,
    )
    return response.choices[0].message.content


def _call_anthropic(query: str, context: str) -> str:
    """Call Anthropic Claude API."""
    import anthropic

    client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=1024,
        system=SYSTEM_PROMPT.format(context=context),
        messages=[{"role": "user", "content": query}],
    )
    return response.content[0].text

def generate_answer(query: str, retrieved_chunks: List[Tuple[Dict, float]]) -> Dict:
    """
    Generate a grounded answer using the configured LLM.

    Args:
        query: The user's question.
        retrieved_chunks: List of (chunk_dict, distance) from vector search.

    Returns:
        Dict with 'answer', 'sources' (list of source names), and 'chunks_used'.
    """
    context = _format_context(retrieved_chunks)
    provider = get_llm_provider()

    if provider == "gemini":
        answer = _call_gemini(query, context)
    elif provider == "openai":
        answer = _call_openai(query, context)
    elif provider == "anthropic":
        answer = _call_anthropic(query, context)
    else:
        raise ValueError(f"Unknown LLM provider: {provider}")

    sources = list({chunk["source"] for chunk, _ in retrieved_chunks})

    return {
        "answer": answer,
        "sources": sources,
        "chunks_used": [
            {"source": chunk["source"], "content": chunk["content"], "score": score}
            for chunk, score in retrieved_chunks
        ],
    }
