"""Runnable Scratch Prototype 1: Append-Only WAL + MemTable + Sorted SSTable LSM KV Engine."""
import hashlib
import tempfile
from pathlib import Path


class MiniLSMKV:
    """Deterministic toy LSM-Tree supporting WAL durability and SSTable flush."""

    def __init__(self, workdir: Path, flush_threshold: int = 4) -> None:
        self.workdir = workdir
        self.workdir.mkdir(parents=True, exist_ok=True)
        self.wal_path = self.workdir / "wal.log"
        self.sstable_path = self.workdir / "sstable_0.dat"
        self.flush_threshold = flush_threshold
        self.memtable: dict[str, str] = {}

    def put(self, key: str, value: str) -> None:
        with self.wal_path.open("a", encoding="utf-8") as fh:
            fh.write(f"PUT\t{key}\t{value}\n")
        self.memtable[key] = value
        if len(self.memtable) >= self.flush_threshold:
            self.flush()

    def flush(self) -> None:
        merged = self._read_sstable()
        merged.update(self.memtable)
        lines = [f"{k}\t{v}\n" for k, v in sorted(merged.items())]
        self.sstable_path.write_text("".join(lines), encoding="utf-8")
        self.memtable.clear()

    def _read_sstable(self) -> dict[str, str]:
        if not self.sstable_path.is_file():
            return {}
        data: dict[str, str] = {}
        for line in self.sstable_path.read_text(encoding="utf-8").splitlines():
            if "\t" in line:
                k, v = line.split("\t", 1)
                data[k] = v
        return data

    def get(self, key: str) -> str | None:
        if key in self.memtable:
            return self.memtable[key]
        return self._read_sstable().get(key)


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        db = MiniLSMKV(Path(tmp), flush_threshold=3)
        for idx in range(5):
            db.put(f"k{idx}", f"v{idx * 10}")
        assert db.get("k0") == "v0"
        assert db.get("k4") == "v40"
        digest = hashlib.sha256(db.sstable_path.read_bytes()).hexdigest()[:12]
        print(f"PROTOTYPE:mini_lsm_kv:VERIFIED sstable_sha256={digest}")
