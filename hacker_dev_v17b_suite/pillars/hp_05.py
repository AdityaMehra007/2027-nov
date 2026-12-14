"""V17B Hyper-Pillar HP-05: C++23 RTOS, OpenQASM 3.0 & SystemVerilog Verification."""

PILLAR_META = {
  "pillar_id": "HP-05",
  "name": "C++23 RTOS, OpenQASM 3.0 & SystemVerilog Verification",
  "domain": "HARDWARE",
  "primary_engine": "verify_cpp23_rtos_headers",
  "verification_invariant": "MISRA-C++ zero-heap checks & structural verification green",
  "hitl_gated": false
}

def describe() -> dict[str, object]:
    """Return verified hyper-pillar metadata cleanly."""
    return dict(PILLAR_META)
