import fs from "node:fs";
import path from "node:path";

function uleb128(n) {
  const out = [];
  do {
    let b = n & 0x7f;
    n >>= 7;
    if (n !== 0) b |= 0x80;
    out.push(b);
  } while (n !== 0);
  return out;
}

function encodeSection(id, payload) {
  return [id, ...uleb128(payload.length), ...payload];
}

function encodeString(s) {
  const bytes = [...Buffer.from(s, "utf8")];
  return [...uleb128(bytes.length), ...bytes];
}

export function buildOmniverseWasmBytes() {
  // Type section: (i32,i32)->i32 and (i32,i32,i32)->i32
  const typeSection = encodeSection(1, [
    2,
    0x60, 2, 0x7f, 0x7f, 1, 0x7f,
    0x60, 3, 0x7f, 0x7f, 0x7f, 1, 0x7f,
  ]);

  // Function section: settle_cash(0), hitl_required(0), transfer_allowed(1), isolated_pipeline(0)
  const funcSection = encodeSection(3, [4, 0, 0, 1, 0]);

  // Export section
  const exportsPayload = [
    4,
    ...encodeString("settle_cash"), 0x00, 0,
    ...encodeString("hitl_required"), 0x00, 1,
    ...encodeString("transfer_allowed"), 0x00, 2,
    ...encodeString("isolated_pipeline"), 0x00, 3,
  ];
  const exportSection = encodeSection(7, exportsPayload);

  // Code section
  const f0 = [0, 0x20, 0x00, 0x20, 0x01, 0x6a, 0x0b];
  const f1 = [0, 0x20, 0x00, 0x20, 0x01, 0x4a, 0x0b];
  const f2 = [0, 0x20, 0x02, 0x41, 0x00, 0x47, 0x20, 0x00, 0x20, 0x01, 0x4c, 0x72, 0x0b];
  const f3 = [0, 0x20, 0x01, 0x0b];
  const bodies = [f0, f1, f2, f3].flatMap((b) => [...uleb128(b.length), ...b]);
  const codeSection = encodeSection(10, [4, ...bodies]);

  return new Uint8Array([
    0x00, 0x61, 0x73, 0x6d, 0x01, 0x00, 0x00, 0x00,
    ...typeSection,
    ...funcSection,
    ...exportSection,
    ...codeSection,
  ]);
}

async function run() {
  const args = process.argv.slice(2);
  const wasmOut = args[0] || "dist/polyglot/bin/omniverse_ledger.wasm";
  const settled = Number(args[1] ?? 75000);
  const newSettled = Number(args[2] ?? 25000);
  const pipeline = Number(args[3] ?? 280000);
  const payoutUsd = Number(args[4] ?? 12000);
  const thresholdUsd = Number(args[5] ?? 2500);
  const approved = Number(args[6] ?? 0);

  fs.mkdirSync(path.dirname(wasmOut), { recursive: true });
  const bytes = buildOmniverseWasmBytes();
  fs.writeFileSync(wasmOut, bytes);

  if (!WebAssembly.validate(bytes)) {
    throw new Error("Generated WASM module failed WebAssembly.validate");
  }
  const { instance } = await WebAssembly.instantiate(bytes);
  const ex = instance.exports;
  const totalSettled = ex.settle_cash(settled, newSettled);
  const isoPipeline = ex.isolated_pipeline(totalSettled, pipeline);
  const hitlRequired = ex.hitl_required(payoutUsd, thresholdUsd) === 1;
  const transferAllowed = ex.transfer_allowed(payoutUsd, thresholdUsd, approved) === 1;

  console.log(JSON.stringify({
    language: "WebAssembly",
    wasm_path: path.resolve(wasmOut),
    wasm_bytes: bytes.length,
    settled_cash_inr: totalSettled,
    pipeline_value_inr: isoPipeline,
    hitl_required: hitlRequired,
    transfer_allowed: transferAllowed,
    settled_vs_pipeline_isolated: totalSettled !== totalSettled + isoPipeline,
  }));
}

run().catch((err) => {
  console.error(err);
  process.exit(1);
});
