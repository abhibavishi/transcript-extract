#!/usr/bin/env python3
"""Discover and read transcript files from client folders."""

import json
import os
import sys
from pathlib import Path
from typing import List, Dict, Any

# Add scripts directory to path for imports
sys.path.insert(0, str(Path(__file__).parent))

from utils.chunking import estimate_word_count, chunk_text, get_chunk_context


def discover_transcripts(client_name: str, base_path: str = ".") -> List[Dict[str, Any]]:
    """
    Discover all transcript files for a client.

    Args:
        client_name: Name of the client folder
        base_path: Base path of the project

    Returns:
        List of transcript metadata dicts with path, name, word_count
    """
    client_dir = Path(base_path) / "clients" / client_name

    if not client_dir.exists():
        return []

    transcripts = []
    extensions = {'.md', '.txt', '.markdown'}

    for file_path in sorted(client_dir.iterdir()):
        if file_path.is_file() and file_path.suffix.lower() in extensions:
            content = file_path.read_text(encoding='utf-8')
            word_count = estimate_word_count(content)

            transcripts.append({
                "path": str(file_path),
                "name": file_path.stem,
                "extension": file_path.suffix,
                "word_count": word_count,
                "needs_chunking": word_count > 8000
            })

    return transcripts


def read_transcript(file_path: str) -> Dict[str, Any]:
    """
    Read a transcript file and return content with metadata.

    Args:
        file_path: Path to the transcript file

    Returns:
        Dict with content, word_count, and chunks if needed
    """
    path = Path(file_path)

    if not path.exists():
        return {"error": f"File not found: {file_path}"}

    content = path.read_text(encoding='utf-8')
    word_count = estimate_word_count(content)

    result = {
        "path": str(path),
        "name": path.stem,
        "content": content,
        "word_count": word_count
    }

    if word_count > 8000:
        chunks = chunk_text(content)
        result["chunks"] = [
            {
                "index": idx,
                "content": chunk_content,
                "context": get_chunk_context(idx, len(chunks))
            }
            for idx, chunk_content in chunks
        ]
        result["total_chunks"] = len(chunks)

    return result


def main():
    """CLI interface for transcript operations."""
    if len(sys.argv) < 2:
        print("Usage: read_transcripts.py <command> [args]")
        print("Commands:")
        print("  discover <client_name>  - List transcripts for a client")
        print("  read <file_path>        - Read a transcript file")
        sys.exit(1)

    command = sys.argv[1]

    if command == "discover":
        if len(sys.argv) < 3:
            print("Error: client_name required")
            sys.exit(1)
        client_name = sys.argv[2]
        base_path = sys.argv[3] if len(sys.argv) > 3 else "."
        result = discover_transcripts(client_name, base_path)
        print(json.dumps(result, indent=2))

    elif command == "read":
        if len(sys.argv) < 3:
            print("Error: file_path required")
            sys.exit(1)
        file_path = sys.argv[2]
        result = read_transcript(file_path)
        print(json.dumps(result, indent=2))

    else:
        print(f"Unknown command: {command}")
        sys.exit(1)


if __name__ == "__main__":
    main()
