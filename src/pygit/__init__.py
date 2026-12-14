"""PyGit - Canonical Git implementation from scratch in Python."""

from pygit.diff import compute_diff
from pygit.index import GitIndex, IndexEntry
from pygit.objects import (
    Blob,
    Commit,
    GitObject,
    Tree,
    TreeEntry,
    hash_object,
    read_object,
)
from pygit.repository import GitRepository, find_repo, init_repo
from pygit.status import GitStatus, get_status

__version__ = "0.1.0"
__all__ = [
    "Blob",
    "Commit",
    "GitIndex",
    "GitObject",
    "GitRepository",
    "GitStatus",
    "IndexEntry",
    "Tree",
    "TreeEntry",
    "compute_diff",
    "find_repo",
    "get_status",
    "hash_object",
    "init_repo",
    "read_object",
]
