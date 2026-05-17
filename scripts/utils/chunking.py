"""Text chunking utilities for processing long transcripts."""

import re
from typing import List, Tuple


def estimate_word_count(text: str) -> int:
    """Estimate word count in text."""
    return len(text.split())


def chunk_text(text: str, max_words: int = 8000, overlap_words: int = 200) -> List[Tuple[int, str]]:
    """
    Split text into chunks that fit within word limits.

    Args:
        text: The full transcript text
        max_words: Maximum words per chunk (default 8000)
        overlap_words: Words to overlap between chunks for context

    Returns:
        List of (chunk_index, chunk_text) tuples
    """
    words = text.split()
    total_words = len(words)

    if total_words <= max_words:
        return [(0, text)]

    chunks = []
    chunk_idx = 0
    start = 0

    while start < total_words:
        end = min(start + max_words, total_words)

        # Try to break at paragraph or sentence boundary
        if end < total_words:
            chunk_text_raw = ' '.join(words[start:end])

            # Look for last paragraph break
            last_para = chunk_text_raw.rfind('\n\n')
            if last_para > len(chunk_text_raw) * 0.7:
                end = start + len(chunk_text_raw[:last_para].split())
            else:
                # Look for last sentence break
                last_sentence = max(
                    chunk_text_raw.rfind('. '),
                    chunk_text_raw.rfind('? '),
                    chunk_text_raw.rfind('! ')
                )
                if last_sentence > len(chunk_text_raw) * 0.7:
                    end = start + len(chunk_text_raw[:last_sentence + 1].split())

        chunk_content = ' '.join(words[start:end])
        chunks.append((chunk_idx, chunk_content))
        chunk_idx += 1

        # Move start position with overlap
        start = end - overlap_words if end < total_words else total_words

    return chunks


def get_chunk_context(chunk_idx: int, total_chunks: int) -> str:
    """Generate context string for a chunk."""
    if total_chunks == 1:
        return ""
    return f"[Chunk {chunk_idx + 1} of {total_chunks}]"
