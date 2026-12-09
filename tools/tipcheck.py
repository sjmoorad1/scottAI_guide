"""Check every tip pair: each data-tip key appears exactly twice with identical text and markup.

Tips appear in their section and again in Reference > Tips (see .claude/CLAUDE.md). Tag both copies'
outer element with the same data-tip="key", then run before committing:
    python3 tools/tipcheck.py        (exit 1 and a diff when a pair differs)
"""
import collections, html.parser, pathlib, re, sys
s = (pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).resolve().parent.parent / "index.html").read_text(encoding="utf-8")
VOID = {'br','img','input','meta','link','hr','use','path','circle','source','rect'}
class P(html.parser.HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True); self.open = []; self.out = collections.defaultdict(list)
    def handle_starttag(self, t, a):
        a = dict(a)
        for rec in self.open: rec[2].append(('<%s>' % t) if t not in VOID else '')
        if t in VOID: return
        for rec in self.open: rec[1] += 1
        if 'data-tip' in a: self.open.append([a['data-tip'], 1, [], self.getpos()[0]])
    def handle_endtag(self, t):
        if t in VOID: return
        done = []
        for rec in self.open:
            rec[1] -= 1; rec[2].append('</%s>' % t)
            if rec[1] == 0: done.append(rec)
        for rec in done:
            self.open.remove(rec)
            body = ''.join(rec[2][:-1])
            self.out[rec[0]].append((rec[3], re.sub(r'\s+', ' ', body).strip()))
    def handle_data(self, d):
        for rec in self.open: rec[2].append(d)
p = P(); p.feed(s)
bad = 0
for k, v in sorted(p.out.items()):
    texts = {t for _, t in v}
    ok = len(v) == 2 and len(texts) == 1
    bad += not ok
    print(('OK  ' if ok else 'DIFF'), k, 'copies', len(v), 'lines', [l for l, _ in v])
    if not ok and len(v) > 1:
        import difflib
        a, b = v[0][1], v[1][1]
        for op in difflib.SequenceMatcher(None, a, b).get_opcodes():
            if op[0] != 'equal': print('   ', op[0], repr(a[op[1]:op[2]][:120]), '|', repr(b[op[3]:op[4]][:120]))
sys.exit(1 if bad else 0)
