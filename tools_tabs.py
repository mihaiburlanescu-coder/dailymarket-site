"""Meniul raportului: Daily Brief + „Analize ▾” (aceeasi structura ca in market_report.py din daily-market).
Rapoartele mai vechi (cu 7 taburi) se convertesc la generarea paginilor; rulat direct, converteste fisierele date."""
import re, sys
NAME = {"ro": "Analize", "en": "Analysis", "de": "Analysen"}
def css(rest):
    c = (".dm-tabs>input{position:absolute;opacity:0;pointer-events:none}"
         ".dm-bar{position:sticky;top:0;z-index:5;background:#f3f4f6;padding:8px 0;display:flex;gap:6px;align-items:center}"
         ".dm-bar label,.dm-dd>span{flex:0 0 auto;padding:9px 14px;border-radius:999px;background:#fff;border:1px solid #e5e7eb;"
         "font-weight:700;font-size:13.5px;cursor:pointer;color:#374151;user-select:none;display:inline-block}"
         ".dm-bar label:hover,.dm-dd>span:hover{border-color:#9ca3af}.dm-panel{display:none}"
         ".dm-dd{position:relative;outline:none}.dm-dd>span b{font-weight:700;display:none}.dm-dd>span i{font-style:normal;margin-left:4px;opacity:.7}"
         ".dm-menu{display:none;position:absolute;left:0;top:100%;padding-top:6px;min-width:190px;z-index:6}"
         ".dm-menu>div{background:#fff;border:1px solid #e5e7eb;border-radius:12px;box-shadow:0 10px 28px rgba(17,24,39,.14);padding:6px}"
         ".dm-dd:hover .dm-menu,.dm-dd:focus .dm-menu,.dm-dd:focus-within .dm-menu{display:block}"
         ".dm-menu label{display:block;border:0;border-radius:8px;padding:9px 12px;background:transparent}"
         ".dm-menu label:hover{background:#f3f4f6}"
         "#dm-brf:checked~.dm-bar label[for=dm-brf]{background:#111827;color:#fff;border-color:#111827}"
         "#dm-brf:checked~.dm-panels #dmp-brf{display:block}")
    return c + "".join(f"#dm-{k}:checked~.dm-bar .dm-dd>span{{background:#111827;color:#fff;border-color:#111827}}"
                       f"#dm-{k}:checked~.dm-bar .dm-dd>span b.c-{k}{{display:inline}}"
                       f"#dm-{k}:checked~.dm-bar .dm-menu label[for=dm-{k}]{{background:#f3f4f6;color:#111827}}"
                       f"#dm-{k}:checked~.dm-panels #dmp-{k}{{display:block}}" for k in rest)
def patch(html, lang):
    m = re.search(r'<div class="dm-bar">((?:<label for="dm-[a-z]+">[^<]*</label>)+)</div>', html)
    if not m or 'dm-dd' in html: return None  # deja convertit / fara taburi
    labs = re.findall(r'<label for="dm-([a-z]+)">([^<]*)</label>', m.group(1))
    rest = [(k, t) for k, t in labs if k != "brf"]
    bar = ('<div class="dm-bar"><label for="dm-brf">Daily Brief</label>'
           f'<div class="dm-dd" tabindex="0"><span>{NAME[lang]}' + "".join(f'<b class="c-{k}">: {t}</b>' for k, t in rest)
           + '<i aria-hidden="true">▾</i></span><div class="dm-menu"><div>'
           + "".join(f'<label for="dm-{k}">{t}</label>' for k, t in rest) + "</div></div></div></div>")
    html = html[:m.start()] + bar + html[m.end():]
    html, n = re.subn(r'<style>\.dm-tabs>input\{.*?</style>', lambda _: f"<style>{css([k for k, _ in rest])}</style>", html, count=1, flags=re.S)
    return html if n else None
if __name__ == "__main__":
    lang = sys.argv[1]
    for f in sys.argv[2:]:
        s = open(f, encoding="utf-8").read(); out = patch(s, lang)
        if out: open(f, "w", encoding="utf-8").write(out); print("ok", f)
        else: print("skip", f)


def upgrade(html, lang):
    return patch(html, lang) or html
