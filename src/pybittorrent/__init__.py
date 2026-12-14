"""
pybittorrent: Zero-dependency BitTorrent Protocol & Bencoding Engine
Built for CASHFLOW INFINITY / ATLAS NEXUS reference architectures.
"""

from .bencode import bdecode, bencode
from .metainfo import Torrent
from .peer import MessageType, PeerHandshake, PeerMessage

__all__ = [
    "MessageType",
    "PeerHandshake",
    "PeerMessage",
    "Torrent",
    "bdecode",
    "bencode",
]
