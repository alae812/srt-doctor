"""Parse, check and repair SRT subtitle files. Standard library only."""
import re
TIME_RE = re.compile(r"(\d+):(\d{2}):(\d{2})[,.](\d{1,3})")

def parse_time(s):
    m = TIME_RE.search(s)
    if not m: raise ValueError(f"bad timestamp: {s!r}")
    h, mi, sec, ms = m.groups()
    return int(h)*3600 + int(mi)*60 + int(sec) + int(ms.ljust(3,'0'))/1000

def fmt_time(t):
    t = max(0.0, t); ms = int(round((t-int(t))*1000)); s = int(t)
    if ms == 1000: s += 1; ms = 0
    return f"{s//3600:02d}:{(s%3600)//60:02d}:{s%60:02d},{ms:03d}"

def parse_srt(text):
    cues = []
    for block in re.split(r"\n\s*\n", text.strip()):
        lines = [l for l in block.splitlines() if l.strip()]
        if not lines: continue
        if lines[0].strip().isdigit(): lines = lines[1:]
        if not lines or "-->" not in lines[0]: continue
        a, b = lines[0].split("-->", 1)
        cues.append({"start": parse_time(a), "end": parse_time(b), "text": "\n".join(lines[1:])})
    return cues

def check(cues, max_chars=42, max_cps=21.0):
    problems = []
    for i, c in enumerate(cues, 1):
        if c["end"] <= c["start"]: problems.append((i, "end<=start"))
        if i > 1 and c["start"] < cues[i-2]["end"]: problems.append((i, "overlap"))
        dur = max(c["end"]-c["start"], 0.001)
        plain = re.sub(r"<[^>]+>", "", c["text"]).replace("\n", " ")
        if len(plain)/dur > max_cps: problems.append((i, "too-fast"))
        for line in c["text"].splitlines():
            if len(re.sub(r"<[^>]+>", "", line)) > max_chars: problems.append((i, "line-too-long"))
    return problems

def repair(cues, min_gap=0.04, min_dur=0.4):
    out = []
    for c in sorted(cues, key=lambda x: x["start"]):
        start, end = c["start"], max(c["end"], c["start"]+min_dur)
        if out and start < out[-1]["end"] + min_gap:
            out[-1]["end"] = max(out[-1]["start"]+min_dur, start-min_gap)
        out.append({"start": start, "end": end, "text": c["text"]})
    return out

def dump_srt(cues):
    return "\n\n".join(f"{i}\n{fmt_time(c['start'])} --> {fmt_time(c['end'])}\n{c['text']}" for i, c in enumerate(cues, 1)) + "\n"
