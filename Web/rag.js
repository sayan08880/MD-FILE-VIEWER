/**
 * Client-side document RAG: chunk by headings, BM25 keyword retrieval.
 * Mirrors the desktop rag.py behaviour for the web build.
 */
(function (global) {
  "use strict";

  const CHUNK_SIZE = 1200;
  const TOP_K = 4;
  const WORD = /[a-z0-9]+(?:'[a-z]+)?/gi;

  function chunkDocument(text) {
    const chunks = [];
    let lines = [];
    let path = [];
    let fence = null;

    function flush() {
      let body = lines.join("\n").trim();
      lines = [];
      const title = path.map((p) => p[1]).join(" > ") || "Introduction";
      while (body) {
        let cut = body.length;
        if (cut > CHUNK_SIZE) {
          const para = body.lastIndexOf("\n\n", CHUNK_SIZE);
          const line = body.lastIndexOf("\n", CHUNK_SIZE);
          cut = Math.max(para, 0) || Math.max(line, 0) || CHUNK_SIZE;
        }
        const piece = body.slice(0, cut).trim();
        if (piece) chunks.push("[" + title + "]\n" + piece);
        body = body.slice(cut).trim();
      }
    }

    text.split(/\r?\n/).forEach((line) => {
      const mark = line.match(/^\s*(```|~~~)/);
      if (mark) {
        fence = fence === mark[1] ? null : fence || mark[1];
      }
      const heading = !fence ? line.match(/^(#{1,6})\s+(.*)/) : null;
      if (heading) {
        flush();
        const level = heading[1].length;
        path = path.filter((p) => p[0] < level);
        path.push([level, heading[2].trim()]);
      }
      lines.push(line);
    });
    flush();
    return chunks.length ? chunks : [text.slice(0, CHUNK_SIZE) || ""];
  }

  function keywordScores(chunks, query) {
    const docs = chunks.map((c) => {
      const counts = Object.create(null);
      const words = c.toLowerCase().match(WORD) || [];
      words.forEach((w) => {
        counts[w] = (counts[w] || 0) + 1;
      });
      return counts;
    });
    const totalLen = docs.reduce((s, d) => s + Object.values(d).reduce((a, b) => a + b, 0), 0);
    const average = totalLen / Math.max(docs.length, 1) || 1;
    const scores = docs.map(() => 0);
    const qWords = new Set((query.toLowerCase().match(WORD) || []));
    qWords.forEach((word) => {
      const hits = docs.filter((d) => d[word]).length;
      if (!hits) return;
      const idf = Math.log(1 + (docs.length - hits + 0.5) / (hits + 0.5));
      docs.forEach((d, i) => {
        const n = d[word] || 0;
        if (!n) return;
        const dl = Object.values(d).reduce((a, b) => a + b, 0);
        scores[i] += (idf * n * 2.5) / (n + 1.5 * (0.25 + 0.75 * dl / average));
      });
    });
    return scores;
  }

  function retrieve(chunks, query, k) {
    k = k || TOP_K;
    if (!chunks.length) return [];
    const scores = keywordScores(chunks, query);
    const ranked = scores
      .map((s, i) => [s, i])
      .filter(([s]) => s > 0)
      .sort((a, b) => b[0] - a[0])
      .slice(0, k)
      .map(([, i]) => i);
    const best = ranked.length ? ranked : Array.from({ length: Math.min(k, chunks.length) }, (_, i) => i);
    return best.sort((a, b) => a - b).map((i) => chunks[i]);
  }

  global.MDRag = { chunkDocument, retrieve, CHUNK_SIZE, TOP_K };
})(typeof window !== "undefined" ? window : globalThis);
