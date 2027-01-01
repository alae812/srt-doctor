import argparse, json, sys
from .core import parse_srt, check, repair, dump_srt

def main(argv=None):
    p = argparse.ArgumentParser(prog="srt-doctor", description="Check and repair SRT subtitle files")
    p.add_argument("file")
    p.add_argument("--fix", action="store_true", help="write repaired SRT to stdout")
    p.add_argument("--json", action="store_true", help="report problems as JSON (for scripts and CI)")
    p.add_argument("--max-chars", type=int, default=42, help="max characters per line (default: 42)")
    p.add_argument("--max-cps", type=float, default=21.0, help="max reading speed in chars/second (default: 21)")
    a = p.parse_args(argv)
    cues = parse_srt(open(a.file, encoding="utf-8").read())
    if a.fix:
        sys.stdout.write(dump_srt(repair(cues))); return 0
    problems = check(cues, max_chars=a.max_chars, max_cps=a.max_cps)
    if a.json:
        print(json.dumps({"cues": len(cues), "problems": [{"cue": i, "kind": k} for i, k in problems]}))
    else:
        for i, kind in problems: print(f"cue {i}: {kind}")
        print(f"{len(cues)} cues, {len(problems)} problems")
    return 1 if problems else 0

def main_entry(): raise SystemExit(main())
if __name__ == "__main__": main_entry()
