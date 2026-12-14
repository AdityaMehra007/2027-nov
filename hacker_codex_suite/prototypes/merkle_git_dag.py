"""Runnable Scratch Prototype 3: Content-Addressed Merkle Git-Like Object Store."""
import hashlib


class MerkleGitDAG:
    """Stores immutable blobs, sorted trees, and parent-linked commits using SHA-256."""

    def __init__(self) -> None:
        self.objects: dict[str, bytes] = {}

    def _put(self, kind: str, payload: bytes) -> str:
        header = f"{kind} {len(payload)}\0".encode("utf-8")
        raw = header + payload
        oid = hashlib.sha256(raw).hexdigest()
        self.objects[oid] = raw
        return oid

    def write_blob(self, content: str) -> str:
        return self._put("blob", content.encode("utf-8"))

    def write_tree(self, entries: dict[str, str]) -> str:
        payload = "\n".join(f"{name}:{oid}" for name, oid in sorted(entries.items())).encode("utf-8")
        return self._put("tree", payload)

    def commit(self, tree_oid: str, message: str, parent: str | None = None) -> str:
        lines = [f"tree {tree_oid}"]
        if parent:
            lines.append(f"parent {parent}")
        lines.append(f"msg {message}")
        return self._put("commit", "\n".join(lines).encode("utf-8"))


if __name__ == "__main__":
    dag = MerkleGitDAG()
    b1 = dag.write_blob("print('hello omniverse')")
    t1 = dag.write_tree({"app.py": b1})
    c1 = dag.commit(t1, "initial verified commit")
    c2 = dag.commit(t1, "second verified commit", parent=c1)
    assert c1 != c2 and len(dag.objects) == 4
    print(f"PROTOTYPE:merkle_git_dag:VERIFIED head={c2[:12]} objects={len(dag.objects)}")
