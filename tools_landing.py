#!/usr/bin/env python3
"""Paginile de abonare pentru reclame (RO/EN/DE): /newsletter.html, /newsletter-en.html, /newsletter-de.html.
Curate, fara meniu complet, fara NAGA si fara „intrare/tinta/stop” (potrivite pentru reclame Meta/Google).
Abonarea scrie direct in Supabase (tabelul subscribers, cheia publica), ca formularul de pe prima pagina.
Rulare: python tools_landing.py"""
from __future__ import annotations

import html
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SITE = "https://dailymarketlab.com"
SUPABASE_URL = "https://atlxahrvzhzrzfhmwwen.supabase.co"
ANON = ("eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImF0bHhhaHJ2emh6cnpmaG13d2VuIiwicm9sZSI6ImFub24i"
        "LCJpYXQiOjE3OTI0ODk2MTUsImV4cCI6MjEwODA2NTYxNX0.1lOoTQP6CYoT-qDg2oGx6EbtJP9ag2CaCxmV3Bj3DhQ")
LOGO = ('<svg width="28" height="28" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#D9A441"/>'
        '<rect x="7" y="13" width="4" height="12" rx="1" fill="#13223A"/><rect x="14" y="7" width="4" height="18" rx="1" fill="#13223A"/>'
        '<rect x="21" y="16" width="4" height="9" rx="1" fill="#13223A"/></svg>')

PAGES = {"ro": "/newsletter.html", "en": "/newsletter-en.html", "de": "/newsletter-de.html"}

T = {
    "ro": dict(
        title="Piețele zilei, explicate clar – gratuit pe email, în fiecare dimineață",
        desc="Un rezumat clar al piețelor înainte de deschidere: 20 de piețe, sentiment, poziționarea din opțiuni și intervale de preț. Gratuit, pe email.",
        kicker="Newsletter gratuit · în fiecare dimineață de lucru",
        h1="Piețele zilei, <em>explicate clar</em>.",
        lede="Înainte de deschiderea burselor primești pe email ce s-a întâmplat pe piețe și ce urmează de văzut, în cuvinte simple.",
        perks=["<b>20 de piețe</b>: indici, aur, petrol, valute, acțiuni și crypto",
               "<b>Sentimentul pieței</b> (frică / lăcomie) și <b>poziționarea din opțiuni</b>",
               "<b>Intervale de preț</b> pentru următoarele zile, verificate pe 20 de ani de istoric",
               "<b>Rezultatele publice</b>: arătăm și greșelile, nu doar ce iese bine"],
        email="Adresa de email", ph="nume@exemplu.ro",
        consent="Am cel puțin 18 ani și sunt de acord ca adresa mea de email să fie folosită doar pentru trimiterea raportului Daily Market. Mă pot dezabona oricând.",
        btn="Vreau raportul gratuit",
        ok="Gata! Primești primul email mâine dimineață. Mulțumim!",
        dup="Adresa aceasta este deja abonată – mulțumim!",
        bad="Scrie o adresă de email validă.", noconsent="Bifează acordul ca să te putem abona.",
        err="Nu am putut salva adresa. Mai încearcă o dată peste câteva minute.",
        see="Vezi raportul de azi pe site →", home="/?lang=ro",
        note="Informativ și educativ, nu este consultanță de investiții. Fără spam, te dezabonezi cu un clic.",
        privacy=("Confidențialitate", "/confidentialitate.html"), terms=("Termeni", "/termeni.html")),
    "en": dict(
        title="The markets, explained clearly – free by email every morning",
        desc="A clear market briefing before the open: 20 markets, sentiment, options positioning and price ranges. Free, by email.",
        kicker="Free newsletter · every weekday morning",
        h1="The markets, <em>explained clearly</em>.",
        lede="Before the markets open, get a plain-language briefing on what moved and what to watch next.",
        perks=["<b>20 markets</b>: indices, gold, oil, currencies, stocks and crypto",
               "<b>Market sentiment</b> (fear / greed) and <b>options positioning</b>",
               "<b>Price ranges</b> for the days ahead, tested on 20 years of history",
               "<b>Public track record</b>: we show the misses, not just the hits"],
        email="Email address", ph="name@example.com",
        consent="I am at least 18 years old and agree that my email address will be used only to send me the Daily Market report. I can unsubscribe at any time.",
        btn="Send me the free briefing",
        ok="Done! Your first email arrives tomorrow morning. Thank you!",
        dup="This address is already subscribed – thank you!",
        bad="Please enter a valid email address.", noconsent="Please tick the consent box so we can subscribe you.",
        err="We could not save your address. Please try again in a few minutes.",
        see="See today's report on the site →", home="/?lang=en",
        note="For information and education only, not investment advice. No spam, unsubscribe with one click.",
        privacy=("Privacy", "/privacy.html"), terms=("Terms", "/terms.html")),
    "de": dict(
        title="Die Märkte, klar erklärt – kostenlos per E-Mail, jeden Morgen",
        desc="Ein klarer Marktüberblick vor Börsenöffnung: 20 Märkte, Stimmung, Positionierung am Optionsmarkt und Kursspannen. Kostenlos per E-Mail.",
        kicker="Kostenloser Newsletter · jeden Werktagmorgen",
        h1="Die Märkte, <em>klar erklärt</em>.",
        lede="Vor Börsenöffnung erhalten Sie per E-Mail, was an den Märkten passiert ist und worauf es als Nächstes ankommt – in einfachen Worten.",
        perks=["<b>20 Märkte</b>: Indizes, Gold, Öl, Devisen, Aktien und Krypto",
               "<b>Marktstimmung</b> (Angst / Gier) und <b>Positionierung am Optionsmarkt</b>",
               "<b>Kursspannen</b> für die nächsten Tage, getestet an 20 Jahren Marktgeschichte",
               "<b>Öffentliche Ergebnisse</b>: Wir zeigen auch die Fehler, nicht nur die Treffer"],
        email="E-Mail-Adresse", ph="name@beispiel.de",
        consent="Ich bin mindestens 18 Jahre alt und bin einverstanden, dass meine E-Mail-Adresse nur für den Versand des Daily-Market-Berichts verwendet wird. Ich kann mich jederzeit abmelden.",
        btn="Kostenlos abonnieren",
        ok="Fertig! Ihre erste E-Mail kommt morgen früh. Vielen Dank!",
        dup="Diese Adresse ist bereits angemeldet – vielen Dank!",
        bad="Bitte geben Sie eine gültige E-Mail-Adresse ein.", noconsent="Bitte bestätigen Sie die Einwilligung, damit wir Sie anmelden können.",
        err="Ihre Adresse konnte nicht gespeichert werden. Bitte versuchen Sie es in ein paar Minuten erneut.",
        see="Den heutigen Bericht auf der Website ansehen →", home="/?lang=de",
        note="Nur zur Information und Bildung, keine Anlageberatung. Kein Spam, Abmeldung mit einem Klick.",
        privacy=("Datenschutz", "/datenschutz.html"), terms=("AGB", "/agb.html")),
}

CSS = """
*{box-sizing:border-box}body{margin:0;background:#EEF1F5;color:#13223A;font-family:'Archivo',-apple-system,Segoe UI,Arial,sans-serif;line-height:1.55}
.top{background:#13223A}.top div{max-width:980px;margin:0 auto;padding:14px 18px;display:flex;align-items:center;gap:10px;color:#fff;font-weight:800;font-size:20px;font-stretch:125%}
.top a{color:inherit;text-decoration:none;display:flex;align-items:center;gap:10px}
.top .lg{margin-left:auto;display:flex;gap:4px}.top .lg a{font-size:12.5px;font-weight:700;color:#C9D5E6;border:1px solid rgba(255,255,255,.28);border-radius:999px;padding:5px 9px;font-stretch:100%}
.top .lg a.on{background:#C9D5E6;color:#13223A}
main{max-width:980px;margin:0 auto;padding:34px 18px 40px;display:grid;grid-template-columns:1.1fr .9fr;gap:34px;align-items:start}
.k{font-size:12.5px;font-weight:800;letter-spacing:.06em;text-transform:uppercase;color:#b45309}
h1{font-size:clamp(32px,5vw,50px);line-height:1.05;font-stretch:80%;margin:8px 0 14px}h1 em{font-style:normal;color:#B7832B}
.lede{font-size:17.5px;color:#334155;margin:0 0 18px;max-width:52ch}
ul{list-style:none;padding:0;margin:0 0 20px}li{position:relative;padding:7px 0 7px 30px;font-size:15.5px}
li:before{content:"";position:absolute;left:4px;top:13px;width:14px;height:14px;border-radius:50%;background:#D9A441;box-shadow:inset 0 0 0 4px #fff3d6}
.see{color:#13223A;font-weight:700}
.card{background:#fff;border:1px solid #D5DCE6;border-radius:18px;padding:22px 20px;box-shadow:0 14px 40px rgba(19,34,58,.08)}
label{display:block;font-weight:700;font-size:14px;margin:0 0 6px}
input[type=email]{width:100%;font:inherit;font-size:16px;padding:12px 14px;border:1px solid #cbd5e1;border-radius:10px}
.chk{display:flex;gap:10px;align-items:flex-start;margin:14px 0;font-size:13px;color:#475569}.chk input{margin-top:3px;flex:none}
button{width:100%;font:inherit;font-weight:800;font-size:16px;background:#D9A441;color:#13223A;border:0;border-radius:999px;padding:13px 18px;cursor:pointer}
button:disabled{opacity:.6}
.msg{min-height:22px;margin-top:10px;font-size:14px}.msg.ok{color:#15803d;font-weight:700}.msg.err{color:#b91c1c}
.note{font-size:12.5px;color:#64748b;margin-top:14px}
footer{max-width:980px;margin:0 auto;padding:0 18px 30px;font-size:12.5px;color:#64748b}footer a{color:inherit}
@media(max-width:760px){main{grid-template-columns:1fr;gap:22px;padding-top:24px}}
"""


def build(lang: str) -> str:
    t = T[lang]
    path = PAGES[lang]
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{SITE}{p}">' for l, p in PAGES.items())
    langs = "".join(f'<a href="{p}" hreflang="{l}"{" class=on" if l == lang else ""}>{l.upper()}</a>' for l, p in PAGES.items())
    perks = "".join(f"<li>{p}</li>" for p in t["perks"])
    js = {k: t[k] for k in ("ok", "dup", "bad", "noconsent", "err")}
    import json
    return f"""<!doctype html>
<html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(t['title'])}</title>
<meta name="description" content="{html.escape(t['desc'])}">
<link rel="canonical" href="{SITE}{path}">{alts}
<meta property="og:type" content="website"><meta property="og:site_name" content="Daily Market">
<meta property="og:title" content="{html.escape(t['title'])}"><meta property="og:description" content="{html.escape(t['desc'])}">
<meta property="og:url" content="{SITE}{path}"><meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<style>{CSS}</style><script src="/ga.js" defer></script></head>
<body>
<header class="top"><div><a href="{t['home']}">{LOGO}Daily Market</a><nav class="lg">{langs}</nav></div></header>
<main>
<section>
<div class="k">{t['kicker']}</div>
<h1>{t['h1']}</h1>
<p class="lede">{html.escape(t['lede'])}</p>
<ul>{perks}</ul>
<a class="see" href="{t['home']}">{html.escape(t['see'])}</a>
</section>
<section class="card">
<form id="f" novalidate>
<label for="em">{html.escape(t['email'])}</label>
<input id="em" type="email" required autocomplete="email" maxlength="254" placeholder="{html.escape(t['ph'])}">
<div class="chk"><input id="ok" type="checkbox" required><label for="ok" style="font-weight:400;margin:0">{html.escape(t['consent'])}</label></div>
<button type="submit">{html.escape(t['btn'])}</button>
<div id="m" class="msg" role="status"></div>
</form>
<p class="note">{html.escape(t['note'])}</p>
</section>
</main>
<footer>© Daily Market · <a href="{t['privacy'][1]}">{t['privacy'][0]}</a> · <a href="{t['terms'][1]}">{t['terms'][0]}</a></footer>
<script>
(function(){{
var T={json.dumps(js, ensure_ascii=False)},U="{SUPABASE_URL}",K="{ANON}",L="{lang}";
function tr(ev,name){{try{{if(localStorage.getItem("dm_nostat")!=="1")fetch(U+"/functions/v1/track",{{method:"POST",keepalive:true,headers:{{"Content-Type":"text/plain"}},body:JSON.stringify({{ev:ev,name:name,path:location.pathname,lang:L,ref:document.referrer,tz:(Intl.DateTimeFormat().resolvedOptions().timeZone||"")}})}}).catch(function(){{}})}}catch(e){{}}}}
tr("view","landing");
var f=document.getElementById("f"),m=document.getElementById("m");
function say(t,ok){{m.textContent=t;m.className="msg "+(ok?"ok":"err")}}
f.onsubmit=async function(e){{
  e.preventDefault();
  var em=document.getElementById("em").value.trim().toLowerCase();
  if(!/^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$/.test(em))return say(T.bad);
  if(!document.getElementById("ok").checked)return say(T.noconsent);
  var b=f.querySelector("button");b.disabled=true;
  try{{
    var r=await fetch(U+"/rest/v1/subscribers",{{method:"POST",headers:{{"apikey":K,"Authorization":"Bearer "+K,"Content-Type":"application/json","Prefer":"return=minimal"}},
      body:JSON.stringify({{email:em,consent:true,source:"landing",lang:L}})}});
    if(r.ok||r.status===409){{try{{localStorage.setItem("dm_sub","1")}}catch(x){{}}
      if(r.ok){{say(T.ok,1);f.reset();tr("subscribe","landing");if(window.dmLead)window.dmLead()}}else say(T.dup,1);}}
    else{{var j=await r.json().catch(function(){{return{{}}}});if(j&&j.code==="23505"){{try{{localStorage.setItem("dm_sub","1")}}catch(x){{}}say(T.dup,1)}}else say(T.err)}}
  }}catch(x){{say(T.err)}}
  b.disabled=false;
}};
}})();
</script>
</body></html>
"""


if __name__ == "__main__":
    for lang, path in PAGES.items():
        (ROOT / path.lstrip("/")).write_text(build(lang), encoding="utf-8")
        print("scris", path)
