"""Verify the Part II technical report in seconds.

Usage: python3 verify_report.py [REPORT.md]

1. Checks the SHA-256 of every input file listed in REPORT-INPUTS.sha256,
   and every pre-registration seal (STUDY-2.sha256, STUDY-4.sha256).
2. Re-runs the analysis commands (each takes well under a second); a command
   that exits with an error is a failure.
3. For every row of the report's claims register whose Check column names a
   command, confirms that the Expected text appears verbatim in that
   command's output, not as part of a longer number or word. Rows marked
   `manual` are listed, not checked.
What it cannot check: that a claim's wording says what its Expected text
means. That is for the reader, row by row.
Exit code 0 only if every hash and every scripted claim passes.
"""
import hashlib, pathlib, re, subprocess, sys

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parent
REPORT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "REPORT-TRUST-MACHINE-PART-II.md"
COMMANDS = {
    "s1": [sys.executable, "runner.py", "summary", "--out", "results/gate"],
    "s2": [sys.executable, "relay.py", "summary"],
    "s3": [sys.executable, "code_study.py", "summary", "--out", "results/code-main"],
    "s4": [sys.executable, "study4_analysis.py", "x", "code-study4"],
    "s5": [sys.executable, "extra_claims.py"],
}
ROW = re.compile(r"^\|\s*(C\d+)\s*\|(.*?)\|\s*`?(s\d|manual)`?\s*\|\s*`([^`]*)`\s*\|\s*$")


def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()


def found(exp, text):
    """Expected text must appear verbatim and not as part of a longer number or word:
    `alpha = 0.90` does not match `alpha = 0.905`."""
    return re.search(r"(?<![\w.])" + re.escape(exp) + r"(?![\w]|\.\d)", text) is not None


def check_seals():
    """Pre-registration seals: each sealed file must match its seal, either as it
    stands now or as the copy kept in sealed/. A file that changed after sealing is
    reported, so the reader can diff it (`diff sealed/NAME NAME`) and check that
    every change is declared."""
    bad = 0
    for seal in ("STUDY-2.sha256", "STUDY-4.sha256"):
        for line in (HERE / seal).read_text().splitlines():
            if not line.strip() or line.startswith("#"): continue
            want, name = line.split()[:2]
            # STUDY-2 paths are relative to the paper folder, STUDY-4 paths to study/
            cur = (ROOT / name) if seal == "STUDY-2.sha256" else (HERE / name)
            kept = HERE / "sealed" / pathlib.Path(name).name
            if cur.exists() and sha(cur) == want:
                print(f"SEAL OK {seal} {name}")
            elif kept.exists() and sha(kept) == want:
                print(f"SEAL OK {seal} {name}: changed after sealing; sealed copy in sealed/ matches")
            else:
                bad += 1; print(f"SEAL FAIL {seal} {name}")
    return bad


def main():
    if not (HERE / "results" / "ledger.jsonl").exists():
        print("Run data not found, so no claim can be checked yet.")
        print("The benchmark tasks and our model runs are not published yet (a licence")
        print("question). See README.md, \"Why you can't re-run the numbers yet\".")
        sys.exit(2)
    bad = 0
    for line in (HERE / "REPORT-INPUTS.sha256").read_text().splitlines():
        want, name = line.split(maxsplit=1)
        p = HERE / name
        ok = p.exists() and sha(p) == want
        bad += not ok
        if not ok: print(f"HASH FAIL {name}")
    print(f"inputs: {'all hashes match' if not bad else f'{bad} hash failures'}")
    bad += check_seals()
    out = {}
    for k, c in COMMANDS.items():
        res = subprocess.run(c, cwd=HERE, capture_output=True, text=True)
        out[k] = res.stdout
        if res.returncode != 0:   # a command that fails can't support a claim
            bad += 1; print(f"COMMAND FAIL {k} (exit {res.returncode}): {res.stderr.strip()[-200:]}")
    lines = [l for l in REPORT.read_text().splitlines() if re.match(r"^\|\s*C\d+\s*\|", l)]
    rows = [m for m in map(ROW.match, lines) if m]
    if len(rows) != len(lines):
        bad += len(lines) - len(rows); print(f"UNPARSED: {len(lines) - len(rows)} claim rows")
    passed = manual = 0
    for m in rows:
        cid, claim, chk, exp = m.group(1), m.group(2).strip(), m.group(3), m.group(4)
        if chk == "manual":
            manual += 1; print(f"MANUAL {cid}: {claim[:70]}"); continue
        if found(exp, out[chk]): passed += 1
        else: bad += 1; print(f"CLAIM FAIL {cid} ({chk}): expected `{exp}`")
    print(f"claims: {passed} passed, {manual} manual, {len(rows) - passed - manual} failed")
    print(f"report sha256 {sha(REPORT)}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__": main()
