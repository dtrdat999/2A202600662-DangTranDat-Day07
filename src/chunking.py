from __future__ import annotations

import math
import re


class FixedSizeChunker:
    """
    Split text into fixed-size chunks with optional overlap.

    Rules:
        - Each chunk is at most chunk_size characters long.
        - Consecutive chunks share overlap characters.
        - The last chunk contains whatever remains.
        - If text is shorter than chunk_size, return [text].
    """

    def __init__(self, chunk_size: int = 500, overlap: int = 50) -> None:
        self.chunk_size = chunk_size
        self.overlap = overlap

    def chunk(self, text: str) -> list[str]:
        if not text:
            return []
        if len(text) <= self.chunk_size:
            return [text]

        step = self.chunk_size - self.overlap
        chunks: list[str] = []
        for start in range(0, len(text), step):
            chunk = text[start : start + self.chunk_size]
            chunks.append(chunk)
            if start + self.chunk_size >= len(text):
                break
        return chunks


class SentenceChunker:
    """
    Split text into chunks of at most max_sentences_per_chunk sentences.

    Sentence detection: split on ". ", "! ", "? " or ".\n".
    Strip extra whitespace from each chunk.
    """

    def __init__(self, max_sentences_per_chunk: int = 3) -> None:
        self.max_sentences_per_chunk = max(1, max_sentences_per_chunk)

    def chunk(self, text: str) -> list[str]:
        if not text or not text.strip():
            return []

        # Split on sentence-ending punctuation followed by whitespace or newline
        # We use a regex that keeps the punctuation with the preceding sentence
        sentences = re.split(r'(?<=[.!?])(?:\s+)', text)

        # Remove empty strings and strip whitespace
        sentences = [s.strip() for s in sentences if s.strip()]

        if not sentences:
            return []

        # Group sentences into chunks of max_sentences_per_chunk
        chunks: list[str] = []
        for i in range(0, len(sentences), self.max_sentences_per_chunk):
            group = sentences[i : i + self.max_sentences_per_chunk]
            chunk = " ".join(group).strip()
            if chunk:
                chunks.append(chunk)

        return chunks


class RecursiveChunker:
    """
    Recursively split text using separators in priority order.

    Default separator priority:
        ["\\n\\n", "\\n", ". ", " ", ""]
    """

    DEFAULT_SEPARATORS = ["\n\n", "\n", ". ", " ", ""]

    def __init__(self, separators: list[str] | None = None, chunk_size: int = 500) -> None:
        self.separators = self.DEFAULT_SEPARATORS if separators is None else list(separators)
        self.chunk_size = chunk_size

    def chunk(self, text: str) -> list[str]:
        if not text or not text.strip():
            return []

        text = text.strip()

        if len(text) <= self.chunk_size:
            return [text]

        # If no separators, fall back to fixed character splitting
        if not self.separators:
            chunks = []
            for i in range(0, len(text), self.chunk_size):
                part = text[i : i + self.chunk_size].strip()
                if part:
                    chunks.append(part)
            return chunks

        result = self._split(text, self.separators)
        # Remove empty chunks
        return [c for c in result if c.strip()]

    def _split(self, current_text: str, remaining_separators: list[str]) -> list[str]:
        # Base case: text fits within chunk_size
        if len(current_text) <= self.chunk_size:
            stripped = current_text.strip()
            return [stripped] if stripped else []

        # If no separators remain, split by fixed character chunks
        if not remaining_separators:
            chunks = []
            for i in range(0, len(current_text), self.chunk_size):
                part = current_text[i : i + self.chunk_size].strip()
                if part:
                    chunks.append(part)
            return chunks

        separator = remaining_separators[0]
        next_separators = remaining_separators[1:]

        # If separator is empty string, split by characters
        if separator == "":
            chunks = []
            for i in range(0, len(current_text), self.chunk_size):
                part = current_text[i : i + self.chunk_size].strip()
                if part:
                    chunks.append(part)
            return chunks

        # Split by current separator
        parts = current_text.split(separator)

        # Merge small parts together and recurse on oversized parts
        result: list[str] = []
        current_group = ""

        for part in parts:
            if not part:
                continue

            # Try adding part to current group
            if current_group:
                candidate = current_group + separator + part
            else:
                candidate = part

            if len(candidate) <= self.chunk_size:
                current_group = candidate
            else:
                # Flush current group if it exists
                if current_group:
                    stripped = current_group.strip()
                    if stripped:
                        result.append(stripped)
                    current_group = ""

                # If part itself fits, start a new group with it
                if len(part) <= self.chunk_size:
                    current_group = part
                else:
                    # Recurse with remaining separators
                    sub_chunks = self._split(part, next_separators)
                    result.extend(sub_chunks)

        # Flush remaining group
        if current_group:
            stripped = current_group.strip()
            if stripped:
                result.append(stripped)

        return result


def _dot(a: list[float], b: list[float]) -> float:
    return sum(x * y for x, y in zip(a, b))


def compute_similarity(vec_a: list[float], vec_b: list[float]) -> float:
    """ 
    Compute cosine similarity between two vectors.

    cosine_similarity = dot(a, b) / (||a|| * ||b||)

    Returns 0.0 if either vector has zero magnitude.
    """
    dot_product = _dot(vec_a, vec_b)
    norm_a = math.sqrt(_dot(vec_a, vec_a))
    norm_b = math.sqrt(_dot(vec_b, vec_b))

    if norm_a == 0.0 or norm_b == 0.0:
        return 0.0

    return dot_product / (norm_a * norm_b)


class ChunkingStrategyComparator:
    """Run all built-in chunking strategies and compare their results."""

    def compare(self, text: str, chunk_size: int = 200) -> dict:
        strategies = {
            "fixed_size": FixedSizeChunker(chunk_size=chunk_size, overlap=0),
            "by_sentences": SentenceChunker(),
            "recursive": RecursiveChunker(chunk_size=chunk_size),
        }

        result = {}
        for name, chunker in strategies.items():
            chunks = chunker.chunk(text)
            count = len(chunks)
            avg_length = sum(len(c) for c in chunks) / count if count > 0 else 0
            result[name] = {
                "count": count,
                "avg_length": avg_length,
                "chunks": chunks,
            }

        return result
