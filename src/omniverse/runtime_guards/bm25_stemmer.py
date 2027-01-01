"""Zero-dependency morphological stemmer & FTS5 query builder (Hermes BM25 pattern)."""

from __future__ import annotations

import re

_TOKEN_RE = re.compile(r"[A-Za-z0-9]+")


def stem_token(token: str) -> str:
    """Apply lightweight deterministic English suffix normalization."""
    w = token.strip().lower()
    if len(w) <= 3:
        return w
    if w.endswith("ies") and len(w) > 4:
        return w[:-3] + "y"
    if w.endswith("ing") and len(w) > 5:
        base = w[:-3]
        if len(base) >= 3 and base[-1] == base[-2]:
            base = base[:-1]
        return base
    if w.endswith("ed") and len(w) > 4:
        base = w[:-2]
        if len(base) >= 3 and base[-1] == base[-2]:
            base = base[:-1]
        return base
    if w.endswith("es") and len(w) > 4 and (w[-3] in "sxz" or w.endswith(("ches", "shes", "ues"))):
        return w[:-1] if w.endswith("ues") else w[:-2]
    if w.endswith("s") and not w.endswith("ss") and len(w) > 3:
        return w[:-1]
    return w


def stem_text(text: str) -> list[str]:
    """Tokenize and stem text into lowercase morphological roots."""
    return [stem_token(tok) for tok in _TOKEN_RE.findall(text)]


def build_stemmed_fts_query(raw: str) -> str:
    """Build a safe SQLite FTS5 prefix-AND query using stemmed tokens."""
    stems = stem_text(raw)
    if not stems:
        return ""
    unique = list(dict.fromkeys(stems))
    return " AND ".join('"' + tok.replace('"', '""') + '"*' for tok in unique)
