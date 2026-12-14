"""Runnable Scratch Prototype 4: Virtual-Node Consistent Hashing Ring."""
import bisect
import hashlib


class ConsistentHashRing:
    """Deterministic distributed sharding ring with virtual nodes."""

    def __init__(self, nodes: list[str], replicas: int = 16) -> None:
        self._ring: list[tuple[int, str]] = []
        self._keys: list[int] = []
        for node in nodes:
            for r in range(replicas):
                h = self._hash(f"{node}#v{r}")
                self._ring.append((h, node))
        self._ring.sort(key=lambda item: item[0])
        self._keys = [item[0] for item in self._ring]

    @staticmethod
    def _hash(key: str) -> int:
        return int(hashlib.sha256(key.encode("utf-8")).hexdigest()[:16], 16)

    def get_node(self, key: str) -> str:
        idx = bisect.bisect_left(self._keys, self._hash(key))
        if idx >= len(self._ring):
            idx = 0
        return self._ring[idx][1]


if __name__ == "__main__":
    ring = ConsistentHashRing(["blr-node-1", "nyc-node-2", "lon-node-3", "sgp-node-4"])
    mapped = {f"tenant-{i}": ring.get_node(f"tenant-{i}") for i in range(200)}
    assert len(set(mapped.values())) == 4
    print(f"PROTOTYPE:consistent_hash_ring:VERIFIED shards={len(set(mapped.values()))} keys={len(mapped)}")
