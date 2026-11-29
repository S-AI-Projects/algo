#!/usr/bin/env python3
"""Compile and check the Rust function example published in rust-5.md."""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
ARTICLE = ROOT / "docs/languages/Rust/rust-5.md"
EVIDENCE = Path(__file__).resolve().parent
GREETING = "Welcome to Rust!\n"


def rust_blocks(markdown: str) -> list[str]:
    return re.findall(r"```rust\s*\n(.*?)\n```", markdown, flags=re.DOTALL)


def compile_and_run(source: str, rustc: str, temp_dir: Path, name: str) -> str:
    source_path = temp_dir / f"{name}.rs"
    binary_path = temp_dir / name
    source_path.write_text(source)
    subprocess.run(
        [rustc, "--edition=2021", str(source_path), "-o", str(binary_path)],
        check=True,
        capture_output=True,
        text=True,
    )
    result = subprocess.run([str(binary_path)], check=True, capture_output=True, text=True)
    return result.stdout


def assert_output(label: str, actual: str, expected: str) -> None:
    assert actual == expected, (
        f"{label}: expected {expected!r}, got {actual!r}"
    )


def deliberate_failure() -> None:
    # This intentionally wrong expectation must fail the check.
    assert_output("deliberate wrong-result check", GREETING, "This is wrong\n")


def main() -> int:
    if "--deliberate-failure" in sys.argv:
        deliberate_failure()

    rustc = shutil.which("rustc")
    if not rustc:
        raise RuntimeError("rustc was not found on PATH; install Rust before running this checker")

    blocks = rust_blocks(ARTICLE.read_text())
    # These are the literal first worked example and following six published main bodies.
    if len(blocks) < 8:
        raise RuntimeError(f"expected at least eight Rust blocks, found {len(blocks)}")
    original_program = blocks[1]
    match = re.search(r"(?ms)^fn greet\(\) \{.*?^\}\s*", original_program)
    if not match:
        raise RuntimeError("could not extract fn greet() from the article's worked example")
    greet_definition = match.group(0).strip() + "\n\n"
    variation_programs = blocks[2:8]
    call_counts = [0, 2, 3, 4, 5, 6]
    if len(variation_programs) != len(call_counts):
        raise RuntimeError("could not extract all six published invocation variations")

    input_lines = [
        "Original worked example: no parameters; main invokes greet() once.",
        "Boundary and variations: published main bodies invoke greet 0, 2, 3, 4, 5, and 6 times.",
    ]
    (EVIDENCE / "input.txt").write_text("\n".join(input_lines) + "\n")
    expected_lines = ["Original program: Welcome to Rust!", "Boundary (0 calls): <empty>"]
    actual_lines: list[str] = []
    invariant_lines = [
        "Invariant: after n completed greet() calls, stdout contains exactly n copies of 'Welcome to Rust!\\n'.",
        "The function takes no input, modifies no caller-owned value, and returns unit ().",
    ]

    with tempfile.TemporaryDirectory(prefix="r61-t034-") as scratch:
        temp_dir = Path(scratch)
        original_actual = compile_and_run(original_program, rustc, temp_dir, "original")
        assert_output("original worked example", original_actual, GREETING)
        actual_lines.append(f"Original program: {original_actual!r}")
        print("PASS original worked example: output matches the article")

        for count, main_body in zip(call_counts, variation_programs):
            program = greet_definition + main_body.strip() + "\n"
            actual = compile_and_run(program, rustc, temp_dir, f"calls_{count}")
            expected = GREETING * count
            label = "boundary (0 calls)" if count == 0 else f"variation ({count} calls)"
            assert_output(label, actual, expected)
            expected_lines.append(f"{label}: {expected!r}")
            actual_lines.append(f"{label}: {actual!r}")
            print(f"PASS {label}: invariant holds")
            if count == 3:
                invariant_lines.append(f"Trace after three calls: stdout is {actual!r} (three lines).")

    # Prove the assertion itself rejects an incorrect expected result.
    wrong_result = subprocess.run(
        [sys.executable, str(Path(__file__).resolve()), "--deliberate-failure"],
        capture_output=True,
        text=True,
    )
    if wrong_result.returncode == 0:
        raise AssertionError("deliberate wrong-result assertion unexpectedly exited zero")
    print(f"PASS deliberate wrong-result assertion: exited {wrong_result.returncode} (non-zero)")
    (EVIDENCE / "deliberate_failure.txt").write_text(
        "Command: python3 work/R61-T034/check.py --deliberate-failure\n"
        f"Exit status: {wrong_result.returncode} (expected non-zero)\n"
        f"Assertion output: {wrong_result.stderr.strip()}\n"
    )

    (EVIDENCE / "expected.txt").write_text("\n".join(expected_lines) + "\n")
    (EVIDENCE / "actual.txt").write_text("\n".join(actual_lines) + "\n")
    (EVIDENCE / "invariant.txt").write_text("\n".join(invariant_lines) + "\n")
    print("PASS all Rust article examples and invariant checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
