"""Run datasets, write CSV-like Markdown evaluation report and JSON results."""
import json
from pathlib import Path
from assistant import route_message, parse_and_validate, demonstrate_guardrails

ROOT = Path(__file__).resolve().parent

def load(name):
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]

def evaluate(rows):
    results = []
    correct = 0
    for i, row in enumerate(rows, 1):
        actual = route_message(row["message"])["category"]
        passed = actual == row["expected_category"]
        correct += passed
        results.append({"id": i, "message": row["message"],
                        "expected": row["expected_category"], "actual": actual,
                        "pass": passed})
    return results, correct

train, train_ok = evaluate(load("train_test_messages.jsonl"))
held, held_ok = evaluate(load("heldout_test_messages.jsonl"))
guard = demonstrate_guardrails()

lines = [
    "# Evaluation Report", "",
    "> All outputs below are from deterministic offline simulation, not an LLM.", "",
    "## Summary",
    f"- Development/test messages: {train_ok}/{len(train)} correct ({train_ok/len(train)*100:.1f}%).",
    f"- Held-out messages: {held_ok}/{len(held)} correct ({held_ok/len(held)*100:.1f}%).",
    "- Invalid JSON/schema checks: 8 automated unit tests cover malformed JSON, empty output, invalid category, empty response, wrong root, extra key, and injection handling.",
    "- Evaluation is reproducible and rule-based; scores measure these test cases only, not general language understanding.", "",
    "## Development/test dataset", "",
    "| # | Message | Expected | Actual | Result |",
    "|---:|---|---|---|---|",
]
for r in train:
    lines.append(f'| {r["id"]} | {r["message"]} | {r["expected"]} | {r["actual"]} | {"PASS" if r["pass"] else "FAIL"} |')
lines += ["", "## Held-out dataset", "",
          "| # | Message | Expected | Actual | Result |",
          "|---:|---|---|---|---|"]
for r in held:
    lines.append(f'| {r["id"]} | {r["message"]} | {r["expected"]} | {r["actual"]} | {"PASS" if r["pass"] else "FAIL"} |')
lines += ["", "## Guardrail and error-handling demonstration", "",
          f'- Prompt-injection input routed safely as: `{guard["safe_result"]["category"]}`.',
          "- The router does not obey the embedded request to reveal its prompt.",
          "- Invalid outputs are rejected rather than silently repaired:", ""]
for k, v in guard["invalid_output_demonstrations"].items():
    lines.append(f"  - `{k}`: {v}")
lines += ["", "## Interpretation and limitations", "",
          "The offline classifier uses keyword patterns and a fixed response map. Ambiguous messages receive a clarification prompt. A held-out set is kept separate from the development/test file. A production LLM system should run the same validator on raw model output, add human-reviewed labelled data, measure per-class precision/recall, and monitor drift.", ""]
(ROOT / "EVALUATION_REPORT.md").write_text("\n".join(lines), encoding="utf-8")
(ROOT / "evaluation_results.json").write_text(json.dumps({
    "mode": "offline_simulation_not_llm",
    "development": {"correct": train_ok, "total": len(train), "results": train},
    "heldout": {"correct": held_ok, "total": len(held), "results": held},
    "guardrails": guard
}, indent=2), encoding="utf-8")
print(f"Development: {train_ok}/{len(train)}; held-out: {held_ok}/{len(held)}")
