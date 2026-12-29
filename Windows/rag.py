"""Small RAG helper: split Markdown into chunks and pick the ones that match a question."""
import math
import re
from collections import Counter

CHUNK_SIZE = 1500        # characters per chunk
FULL_DOC_LIMIT = 8000    # smaller documents are sent whole, no retrieval needed
TOP_K = 6
# Split on spaces and punctuation; keeps Bengali/Hindi vowel signs inside words.
WORD = re.compile(r"[^\s!-/:-@\[-`{-~\u0964\u0965]+")


def chunk_markdown(text, size=CHUNK_SIZE):
    """Split by headings; every chunk starts with its heading path."""
    chunks, path, lines, fence = [], [], [], None

    def flush():
        body = "\n".join(lines).strip()
        lines.clear()
        title = " > ".join(t for _, t in path) or "Introduction"
        while body:
            cut = len(body)
            if cut > size:  # prefer a paragraph, then a line break
                cut = max(body.rfind("\n\n", 0, size), 0) or max(body.rfind("\n", 0, size), 0) or size
            chunks.append(f"[{title}]\n{body[:cut].strip()}")
            body = body[cut:].strip()

    for line in text.splitlines():
        mark = re.match(r"\s*(```|~~~)", line)
        if mark:
            fence = None if fence == mark[1] else fence or mark[1]
        heading = None if fence else re.match(r"(#{1,6})\s+(.*)", line)
        if heading:
            flush()
            level = len(heading[1])
            path[:] = [p for p in path if p[0] < level] + [(level, heading[2].strip())]
        lines.append(line)
    flush()
    return chunks


def keyword_scores(chunks, query):
    """BM25 keyword ranking (works offline)."""
    docs = [Counter(WORD.findall(c.lower())) for c in chunks]
    average = sum(sum(d.values()) for d in docs) / max(len(docs), 1) or 1
    scores = [0.0] * len(docs)
    for word in set(WORD.findall(query.lower())):
        hits = sum(word in d for d in docs)
        if not hits:
            continue
        idf = math.log(1 + (len(docs) - hits + 0.5) / (hits + 0.5))
        for i, d in enumerate(docs):
            n = d[word]
            scores[i] += idf * n * 2.5 / (n + 1.5 * (0.25 + 0.75 * sum(d.values()) / average))
    return scores


def cosine(a, b):
    norm = math.sqrt(sum(x * x for x in a)) * math.sqrt(sum(x * x for x in b))
    return sum(x * y for x, y in zip(a, b)) / norm if norm else 0.0


def retrieve(chunks, query, vectors=None, query_vector=None, k=TOP_K):
    """Hybrid search: merge keyword and embedding rankings, keep document order."""
    words = keyword_scores(chunks, query)
    rankings = [[i for i in sorted(range(len(chunks)), key=lambda i: -words[i]) if words[i] > 0]]
    if vectors and query_vector and len(vectors) == len(chunks):
        rankings.append(sorted(range(len(chunks)),
                               key=lambda i: -cosine(vectors[i], query_vector)))
    fused = Counter()
    for ranking in rankings:
        for rank, i in enumerate(ranking):
            fused[i] += 1 / (60 + rank)
    best = [i for i, _ in fused.most_common(k)] or list(range(min(k, len(chunks))))
    return [chunks[i] for i in sorted(best)]
