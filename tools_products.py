#!/usr/bin/env python3
"""Genereaza paginile „Produsele noastre” (produse.html) si „Our products” (products.html). Ruleaza: python3 tools_products.py"""
from pathlib import Path

from tools_menu import header as menu_header, PAGES

LOGO = ('<svg width="{s}" height="{s}" viewBox="0 0 32 32" aria-hidden="true"><rect width="32" height="32" rx="7" fill="#D9A441"/>'
        '<rect x="7" y="13" width="4" height="12" rx="1" fill="#13223A"/><rect x="14" y="7" width="4" height="18" rx="1" fill="#13223A"/>'
        '<rect x="21" y="16" width="4" height="9" rx="1" fill="#13223A"/></svg>')
NAGA_URL = "https://go.joinnaga.com/3HLZ7LT/BB33C5/"
EMBLEM = {
    "athena": '<svg viewBox="0 0 64 64" aria-hidden="true"><circle cx="32" cy="32" r="26" fill="none" stroke="#6d4fe0" stroke-width="3"/><circle cx="32" cy="32" r="15" fill="none" stroke="#a48cf5" stroke-width="3"/><circle cx="32" cy="32" r="5" fill="#5b3fc4"/><path d="M32 4v10M32 50v10M4 32h10M50 32h10" stroke="#6d4fe0" stroke-width="3" stroke-linecap="round"/></svg>',
    "odyssey": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M14 40h36l-6 10H20z" fill="#0b6e80"/><path d="M32 10v28" stroke="#053b4a" stroke-width="3"/><path d="M33 12l14 22H33z" fill="#1fb3b0"/><path d="M31 16L19 34h12z" fill="#7fdcd6"/><path d="M8 54c6 0 6-3 12-3s6 3 12 3 6-3 12-3 6 3 12 3" fill="none" stroke="#0e9aa0" stroke-width="3" stroke-linecap="round"/></svg>',
    "portfolio": '<svg viewBox="0 0 64 64" aria-hidden="true"><path d="M8 50l14-14 10 8 22-24" fill="none" stroke="#13223A" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><path d="M44 20h10v10" fill="none" stroke="#D9A441" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/><circle cx="22" cy="36" r="3.5" fill="#D9A441"/><circle cx="32" cy="44" r="3.5" fill="#D9A441"/></svg>',
}

T = {
"ro": {
 "file": "produse.html", "alt": "products.html", "lang": "ro", "home": "./?lang=ro",
 "title": "Produsele noastre · Daily Market", "h1": "Produsele <span>noastre</span>",
 "desc": "Athena, Odyssey și Portofoliul Daily Market: instrumente care transformă complexitatea piețelor în decizii clare și disciplinate.",
 "lead": "Instrumente construite pentru a transforma complexitatea piețelor financiare în decizii clare, disciplinate și bazate pe date.",
 "cta_contact": "Cere detalii", "cta_pf": "Vezi portofoliul live", "pf_url": "./?lang=ro#portofoliu",
 "mail_subj": "Detalii%20despre%20",
 "products": [
  ("athena", "Market Intelligence", "ATHENA", "Market Intelligence. Smarter Trading Decisions.",
   ["Athena este o platformă inteligentă de analiză a piețelor financiare, concepută pentru a transforma informațiile complexe din piața de opțiuni în semnale clare, relevante și ușor de interpretat.",
    "Într-un mediu financiar în care viteza, volatilitatea și volumul informațiilor fac diferența, Athena oferă o perspectivă suplimentară asupra oportunităților de tranzacționare, ajutând utilizatorii să ia decizii mai bine fundamentate."],
   [("Dincolo de analiza tradițională", "Spre deosebire de instrumentele convenționale care se concentrează pe evoluția istorică a prețurilor, Athena valorifică informații din piața de opțiuni, combinând analiza cantitativă cu inteligență artificială și învățare automată."),
    ("Inteligență transformată în acțiune", "Athena urmărește multiple instrumente financiare – acțiuni, indici, mărfuri și alte clase de active – oferind o perspectivă structurată și consecventă asupra piețelor monitorizate."),
    ("SIGNALS", "Fiecare semnal este însoțit de indicatori de încredere, pentru a fi evaluat în contextul propriului profil de risc."),
    ("Construită pentru piețe în continuă schimbare", "Adaptabilitate, evaluare continuă și disciplină statistică, fără dependență de interpretări subiective sau reacții emoționale. Arhitectura modulară permite extinderea instrumentelor monitorizate și integrarea în fluxuri de lucru automatizate.")],
   ("The Athena Advantage", "Mai puțin zgomot. Mai multă claritate. Decizii bazate pe date.",
    "Athena nu promite să prezică viitorul piețelor financiare. Misiunea sa este să transforme complexitatea lor într-un avantaj informațional – un instrument suplimentar pentru identificarea, evaluarea și prioritizarea oportunităților.",
    "Athena — Turning Market Complexity into Actionable Intelligence.")),
  ("odyssey", "Automated & Multi-Market Trading", "ODYSSEY", "Disciplină. Precizie. Consecvență.",
   ["Odyssey este un cont de tranzacționare construit în jurul unui robot complet automat pe indicele german <b>DAX 40</b>. Pe lângă robot, contul tranzacționează și alte instrumente financiare – indici americani, aur, valute, acțiuni și criptomonede –, prin al doilea robot sau prin tranzacții deschise manual, pe baza analizelor Daily Market. Când copiezi Odyssey pe NAGA, copiezi tot contul."],
   [("Nucleul: un robot dedicat DAX", "DAX este unul dintre cei mai dinamici indici din Europa: mișcări rapide, volatilitate ridicată, oportunități zilnice. Robotul Odyssey a fost construit exclusiv pentru această piață și calibrat pe ritmul ei."),
    ("Mai multe piețe, nu doar una", "Când DAX nu oferă oportunități, contul nu stă pe loc. Tranzacțiile pe S&amp;P 500, aur, valute, acțiuni sau criptomonede adaugă rezultate care nu depind de o singură piață."),
    ("Protecția capitalului, înainte de toate", "Fiecare poziție are riscul stabilit din momentul intrării, iar pierderile sunt limitate. La robot, mărimea poziției se calculează automat, iar profitul obținut este protejat pe parcurs."),
    ("Reguli clare, nu emoții", "Frica, lăcomia, graba sau dorința de a recupera o pierdere sunt cele mai mari capcane ale unui trader. Robotul nu le are, iar tranzacțiile manuale pornesc din analiză, nu din impuls."),
    ("Testat în condiții reale", "Odyssey nu este un experiment de laborator. Rulează pe cont real, în condiții reale de piață, și este evaluat și îmbunătățit continuu pe baza rezultatelor obținute.")],
   ("The Odyssey Advantage", "Un robot pe DAX. Mai multe piețe. Un singur cont.",
    "Odyssey nu promite profituri garantate – nicio piață nu le oferă. Misiunea lui este să aducă disciplina unui sistem automat pe DAX și s-o completeze cu oportunități selectate pe alte piețe, într-un singur cont pe care îl poți copia.",
    "Odyssey — Disciplined Trading, Beyond the DAX.")),
  ("portfolio", "Monthly Trend Portfolio", "PORTOFOLIUL DAILY MARKET", "Răbdare. Echilibru. Transparență.",
   ["Portofoliul Daily Market este o strategie de investiții pe termen mediu, gestionată după reguli fixe și reconstruită o dată pe lună. Nu reacționează la fiecare titlu din presă și nu se lasă purtat de zgomotul zilnic. Caută direcțiile puternice ale pieței și le urmează cu răbdare."],
   [("Construit pe trenduri, nu pe zgomot", "Piețele trec prin perioade lungi de creștere și de scădere. Portofoliul identifică piețele cu direcția cea mai clară și mai stabilă și își construiește pozițiile doar acolo."),
    ("Diversificat pe mai multe clase de active", "Indici bursieri, aur, argint, petrol, valute și acțiuni de tehnologie. Portofoliul poate câștiga atât din creșteri, cât și din scăderi – nu depinde de o singură piață sau direcție."),
    ("Riscul, distribuit cu grijă", "Nicio poziție nu domină portofoliul. Piețele agitate primesc o pondere mai mică, cele liniștite o pondere mai mare. Fiecare poziție are un nivel de protecție verificat din oră în oră."),
    ("Reînnoit lunar", "La începutul fiecărei luni, portofoliul se reevaluează complet: pozițiile cu forță rămân, cele care au pierdut-o ies, iar noile oportunități își primesc locul."),
    ("Transparență totală", "Public de la prima zi. Fiecare intrare, fiecare ieșire și fiecare rezultat – câștig sau pierdere – se văd pe dailymarketlab.com. Nimic nu se ascunde și nimic nu se rescrie după rezultat.")],
   ("The Portfolio Advantage", "Mai puțină agitație. Mai multă direcție. Rezultate la vedere.",
    "Portofoliul Daily Market nu promite randamente garantate. Misiunea lui este să arate, lună de lună și la vedere, cum arată o strategie disciplinată, construită pe trendurile pieței și nu pe emoții.",
    "Daily Market Portfolio — Following the Trend, in Plain Sight.")),
 ],
 "signals": [("BUY", "O oportunitate favorabilă unei poziționări de cumpărare."), ("SELL", "O oportunitate favorabilă unei poziționări de vânzare."),
             ("SKIP", "Nicio oportunitate care să îndeplinească criteriile de selecție.")],
 "sig_title": "Un sistem intuitiv de semnale",
 "disc": "Informațiile de pe această pagină au caracter informativ și educativ și nu reprezintă consultanță de investiții sau o recomandare de a cumpăra ori vinde instrumente financiare. Tranzacționarea instrumentelor financiare, în special a celor cu efect de levier, implică un risc ridicat de pierdere a capitalului. Rezultatele trecute nu garantează rezultate viitoare.",
 "foot": '<a href="./?lang=ro">Înapoi la raport</a> · <a href="despre.html">Despre noi</a> · <a href="acuratete.html">Acuratețe</a> · <a href="termeni.html">Termeni și condiții</a> · <a href="confidentialitate.html">Confidențialitate</a> · <a href="mailto:contact@dailymarketlab.com">Contact</a> · <a href="products.html" lang="en" hreflang="en">English</a> · <a href="produkte.html" lang="de" hreflang="de">Deutsch</a>',
 "res": {"h": "Rezultate pentru investitori", "per": "Contul Odyssey copiat pe NAGA · toate tranzacțiile de la 1 septembrie 2026",
  "kpi": [("…", "randament de la 1 septembrie"), ("…", "tranzacții pe profit"), ("…", "scădere maximă"), ("…", "luni pe profit")],
  "note": "Calculat automat, din oră în oră, din toate tranzacțiile închise ale contului copiat pe NAGA: robotul Odyssey pe DAX, plus tranzacțiile adăugate manual sau de alți roboți, pentru că se copiază tot contul. Un investitor care copiază prin NAGA poate avea rezultate puțin diferite (comisionul de profit-sharing, momentul intrării). Performanțele trecute nu garantează rezultate viitoare.",
  "pdf": "Prezentarea pentru investitori (PDF)"},
 "pdf": "Descarcă broșura (PDF)",
 "naga_cta": "Copiază Odyssey pe NAGA →",
 "naga_pf": "Tranzacționează pe NAGA →",
 "naga_note": "Link de afiliere: Daily Market poate primi un comision de la NAGA dacă îți deschizi cont prin acest link. "
              "CFD-urile sunt instrumente complexe și au un risc ridicat de pierdere rapidă a banilor din cauza efectului de levier. "
              "Majoritatea conturilor investitorilor de retail pierd bani când tranzacționează CFD-uri. Gândește-te dacă înțelegi cum "
              "funcționează și dacă îți permiți riscul ridicat de a-ți pierde banii.",
},
"en": {
 "file": "products.html", "alt": "produse.html", "lang": "en", "home": "./",
 "title": "Our products · Daily Market", "h1": "Our <span>products</span>",
 "desc": "Athena, Odyssey and the Daily Market Portfolio: tools that turn market complexity into clear, disciplined decisions.",
 "lead": "Tools built to turn the complexity of financial markets into clear, disciplined, data-driven decisions.",
 "cta_contact": "Ask for details", "cta_pf": "See the live portfolio", "pf_url": "./#portfolio",
 "mail_subj": "Details%20about%20",
 "products": [
  ("athena", "Market Intelligence", "ATHENA", "Market Intelligence. Smarter Trading Decisions.",
   ["Athena is an intelligent financial-market analysis platform, designed to turn complex information from the options market into clear, relevant and easy-to-read signals.",
    "In a financial world where speed, volatility and information volume make the difference, Athena adds another perspective on trading opportunities, helping users make better-founded decisions."],
   [("Beyond traditional analysis", "Unlike conventional tools that focus on historical price action, Athena draws on information from the options market, combining quantitative analysis with artificial intelligence and machine learning."),
    ("Intelligence turned into action", "Athena tracks multiple financial instruments – stocks, indices, commodities and other asset classes – giving a structured, consistent view of the markets it monitors."),
    ("SIGNALS", "Every signal comes with confidence indicators, so it can be weighed against your own risk profile."),
    ("Built for markets that keep changing", "Adaptability, continuous evaluation and statistical discipline, with no reliance on subjective interpretation or emotional reactions. A modular architecture allows more instruments to be added and integration into automated workflows.")],
   ("The Athena Advantage", "Less noise. More clarity. Data-driven decisions.",
    "Athena does not promise to predict the future of financial markets. Its mission is to turn their complexity into an information edge – an additional tool for identifying, assessing and prioritising opportunities.",
    "Athena — Turning Market Complexity into Actionable Intelligence.")),
  ("odyssey", "Automated & Multi-Market Trading", "ODYSSEY", "Discipline. Precision. Consistency.",
   ["Odyssey is a trading account built around a fully automated robot on the German <b>DAX 40</b> index. Alongside the robot, the account also trades other financial instruments – US indices, gold, currencies, stocks and crypto – through a second robot or trades opened manually, based on Daily Market's analysis. When you copy Odyssey on NAGA, you copy the whole account."],
   [("The core: a robot dedicated to the DAX", "The DAX is one of Europe's most dynamic indices: fast moves, high volatility, daily opportunities. The Odyssey robot was built exclusively for this market and tuned to its rhythm."),
    ("Several markets, not just one", "When the DAX offers no opportunities, the account does not sit still. Trades on the S&amp;P 500, gold, currencies, stocks or crypto add results that do not depend on a single market."),
    ("Capital protection first", "Every position has its risk set from the moment of entry, and losses are limited. For the robot, position size is calculated automatically and profit is protected along the way."),
    ("Clear rules, not emotions", "Fear, greed, haste or the urge to win back a loss are a trader's biggest traps. The robot has none of them, and manual trades start from analysis, not impulse."),
    ("Tested in real conditions", "Odyssey is not a lab experiment. It runs on a live account, in real market conditions, and is continuously evaluated and improved based on its results.")],
   ("The Odyssey Advantage", "One robot on the DAX. Several markets. One account.",
    "Odyssey does not promise guaranteed profits – no market offers them. Its mission is to bring the discipline of an automated system to the DAX and complement it with selected opportunities in other markets, in a single account you can copy.",
    "Odyssey — Disciplined Trading, Beyond the DAX.")),
  ("portfolio", "Monthly Trend Portfolio", "DAILY MARKET PORTFOLIO", "Patience. Balance. Transparency.",
   ["The Daily Market Portfolio is a medium-term investment strategy, run by fixed rules and rebuilt once a month. It does not react to every headline and is not carried away by daily noise. It looks for the market's strong directions and follows them patiently."],
   [("Built on trends, not noise", "Markets go through long periods of rising and falling. The portfolio identifies the markets with the clearest, most stable direction and builds its positions only there."),
    ("Diversified across asset classes", "Stock indices, gold, silver, oil, currencies and technology stocks. The portfolio can profit from rises and falls alike – it does not depend on a single market or direction."),
    ("Risk, carefully spread", "No position dominates the portfolio. Volatile markets get a smaller weight, calmer ones a larger weight. Every position has a protective level checked every hour."),
    ("Renewed every month", "At the start of each month the portfolio is fully re-assessed: strong positions stay, those that lost strength leave, and new opportunities take their place."),
    ("Full transparency", "Public from day one. Every entry, every exit and every result – win or loss – is visible on dailymarketlab.com. Nothing is hidden and nothing is rewritten after the fact.")],
   ("The Portfolio Advantage", "Less turbulence. More direction. Results in plain sight.",
    "The Daily Market Portfolio does not promise guaranteed returns. Its mission is to show, month after month and in the open, what a disciplined strategy built on market trends – not emotions – looks like.",
    "Daily Market Portfolio — Following the Trend, in Plain Sight.")),
 ],
 "signals": [("BUY", "An opportunity favouring a buy position."), ("SELL", "An opportunity favouring a sell position."),
             ("SKIP", "No opportunity meeting the selection criteria.")],
 "sig_title": "An intuitive signal system",
 "disc": "The information on this page is for information and education only and is not investment advice or a recommendation to buy or sell financial instruments. Trading financial instruments, especially leveraged ones, carries a high risk of losing capital. Past results do not guarantee future results.",
 "foot": '<a href="./">Back to the report</a> · <a href="about.html">About us</a> · <a href="accuracy.html">Accuracy</a> · <a href="terms.html">Terms &amp; conditions</a> · <a href="privacy.html">Privacy</a> · <a href="mailto:contact@dailymarketlab.com">Contact</a> · <a href="produse.html" lang="ro" hreflang="ro">Română</a> · <a href="produkte.html" lang="de" hreflang="de">Deutsch</a>',
 "res": {"h": "Investor results", "per": "The Odyssey account copied on NAGA · all trades since 1 September 2026",
  "kpi": [("…", "return since 1 September"), ("…", "winning trades"), ("…", "maximum drawdown"), ("…", "profitable months")],
  "note": "Calculated automatically every hour from all closed trades of the account copied on NAGA: the Odyssey robot on the DAX, plus trades added manually or by other robots, since the whole account is copied. An investor copying through NAGA may see slightly different results (profit-sharing fee, entry timing). Past performance does not guarantee future results.",
  "pdf": "Investor presentation (PDF, Romanian)"},
 "pdf": "Download the brochure (PDF)",
 "naga_cta": "Copy Odyssey on NAGA →",
 "naga_pf": "Trade on NAGA →",
 "naga_note": "Affiliate link: Daily Market may receive a commission from NAGA if you open an account through this link. "
              "CFDs are complex instruments and come with a high risk of losing money rapidly due to leverage. "
              "Most retail investor accounts lose money when trading CFDs. Consider whether you understand how CFDs work "
              "and whether you can afford to take the high risk of losing your money.",
},
"de": {
 "file": "produkte.html", "alt": "products.html", "lang": "de", "home": "./?lang=de",
 "title": "Unsere Produkte · Daily Market", "h1": "Unsere <span>Produkte</span>",
 "desc": "Athena, Odyssey und das Daily-Market-Portfolio: Werkzeuge, die die Komplexität der Märkte in klare, disziplinierte Entscheidungen verwandeln.",
 "lead": "Werkzeuge, die die Komplexität der Finanzmärkte in klare, disziplinierte und datenbasierte Entscheidungen verwandeln.",
 "cta_contact": "Details anfragen", "cta_pf": "Zum Live-Portfolio", "pf_url": "./?lang=de#portfolio",
 "mail_subj": "Details%20zu%20",
 "products": [
  ("athena", "Market Intelligence", "ATHENA", "Market Intelligence. Smarter Trading Decisions.",
   ["Athena ist eine intelligente Analyseplattform für die Finanzmärkte. Sie verwandelt komplexe Informationen aus dem Optionsmarkt in klare, relevante und leicht verständliche Signale.",
    "In einem Umfeld, in dem Geschwindigkeit, Volatilität und Informationsmenge den Unterschied machen, bietet Athena einen zusätzlichen Blick auf Handelschancen und hilft, besser begründete Entscheidungen zu treffen."],
   [("Mehr als klassische Analyse", "Anders als herkömmliche Werkzeuge, die sich auf den historischen Kursverlauf konzentrieren, nutzt Athena Informationen aus dem Optionsmarkt und verbindet quantitative Analyse mit künstlicher Intelligenz und maschinellem Lernen."),
    ("Intelligenz, die zur Handlung wird", "Athena verfolgt zahlreiche Finanzinstrumente – Aktien, Indizes, Rohstoffe und weitere Anlageklassen – und bietet einen strukturierten, konsistenten Blick auf die beobachteten Märkte."),
    ("SIGNALS", "Jedes Signal wird von Vertrauensindikatoren begleitet, damit es im Rahmen des eigenen Risikoprofils bewertet werden kann."),
    ("Gebaut für Märkte im ständigen Wandel", "Anpassungsfähigkeit, laufende Bewertung und statistische Disziplin, ohne Abhängigkeit von subjektiven Deutungen oder emotionalen Reaktionen. Die modulare Architektur erlaubt es, weitere Instrumente aufzunehmen und Athena in automatisierte Abläufe einzubinden.")],
   ("The Athena Advantage", "Weniger Rauschen. Mehr Klarheit. Datenbasierte Entscheidungen.",
    "Athena verspricht nicht, die Zukunft der Finanzmärkte vorherzusagen. Ihre Aufgabe ist es, deren Komplexität in einen Informationsvorsprung zu verwandeln – ein zusätzliches Werkzeug, um Chancen zu erkennen, zu bewerten und zu priorisieren.",
    "Athena — Turning Market Complexity into Actionable Intelligence.")),
  ("odyssey", "Automated & Multi-Market Trading", "ODYSSEY", "Disziplin. Präzision. Beständigkeit.",
   ["Odyssey ist ein Handelskonto, aufgebaut um einen vollautomatischen Roboter auf den deutschen Leitindex <b>DAX 40</b>. Neben dem Roboter handelt das Konto auch andere Finanzinstrumente – US-Indizes, Gold, Währungen, Aktien und Kryptowährungen – über einen zweiten Roboter oder manuell eröffnete Trades auf Basis der Daily-Market-Analysen. Wer Odyssey auf NAGA kopiert, kopiert das gesamte Konto."],
   [("Der Kern: ein Roboter nur für den DAX", "Der DAX ist einer der dynamischsten Indizes Europas: schnelle Bewegungen, hohe Volatilität, tägliche Chancen. Der Odyssey-Roboter wurde ausschließlich für diesen Markt gebaut und auf seinen Rhythmus abgestimmt."),
    ("Mehrere Märkte, nicht nur einer", "Wenn der DAX keine Chancen bietet, steht das Konto nicht still. Trades auf S&amp;P 500, Gold, Währungen, Aktien oder Kryptowährungen bringen Ergebnisse, die nicht von einem einzigen Markt abhängen."),
    ("Kapitalschutz zuerst", "Jede Position hat ihr Risiko ab dem Einstieg festgelegt, Verluste sind begrenzt. Beim Roboter wird die Positionsgröße automatisch berechnet und erzielter Gewinn unterwegs abgesichert."),
    ("Klare Regeln statt Emotionen", "Angst, Gier, Eile oder der Wunsch, einen Verlust wieder hereinzuholen, sind die größten Fallen eines Traders. Der Roboter kennt sie nicht, und manuelle Trades beruhen auf Analyse, nicht auf Impuls."),
    ("Unter realen Bedingungen getestet", "Odyssey ist kein Laborexperiment. Er läuft auf einem echten Konto, unter echten Marktbedingungen, und wird auf Basis seiner Ergebnisse laufend bewertet und verbessert.")],
   ("The Odyssey Advantage", "Ein Roboter auf den DAX. Mehrere Märkte. Ein Konto.",
    "Odyssey verspricht keine garantierten Gewinne – kein Markt bietet sie. Seine Aufgabe ist es, die Disziplin eines automatischen Systems auf den DAX zu bringen und sie mit ausgewählten Chancen auf anderen Märkten zu ergänzen – in einem einzigen Konto, das Sie kopieren können.",
    "Odyssey — Disciplined Trading, Beyond the DAX.")),
  ("portfolio", "Monthly Trend Portfolio", "DAS DAILY-MARKET-PORTFOLIO", "Geduld. Ausgewogenheit. Transparenz.",
   ["Das Daily-Market-Portfolio ist eine mittelfristige Anlagestrategie, die nach festen Regeln geführt und einmal im Monat neu aufgebaut wird. Es reagiert nicht auf jede Schlagzeile und lässt sich nicht vom täglichen Rauschen treiben. Es sucht die starken Richtungen des Marktes und folgt ihnen mit Geduld."],
   [("Auf Trends gebaut, nicht auf Rauschen", "Märkte durchlaufen lange Phasen des Anstiegs und des Rückgangs. Das Portfolio erkennt die Märkte mit der klarsten und stabilsten Richtung und baut nur dort Positionen auf."),
    ("Über mehrere Anlageklassen gestreut", "Aktienindizes, Gold, Silber, Öl, Devisen und Technologieaktien. Das Portfolio kann sowohl an steigenden als auch an fallenden Kursen verdienen – es hängt nicht von einem einzelnen Markt oder einer Richtung ab."),
    ("Das Risiko, sorgfältig verteilt", "Keine Position dominiert das Portfolio. Unruhige Märkte erhalten ein kleineres Gewicht, ruhige ein größeres. Jede Position hat ein Schutzniveau, das stündlich geprüft wird."),
    ("Monatlich erneuert", "Zu Beginn jedes Monats wird das Portfolio vollständig neu bewertet: Positionen mit Kraft bleiben, solche, die sie verloren haben, fliegen raus, und neue Chancen bekommen ihren Platz."),
    ("Volle Transparenz", "Öffentlich vom ersten Tag an. Jeder Einstieg, jeder Ausstieg und jedes Ergebnis – Gewinn oder Verlust – ist auf dailymarketlab.com sichtbar. Nichts wird versteckt und nichts nachträglich umgeschrieben.")],
   ("The Portfolio Advantage", "Weniger Hektik. Mehr Richtung. Ergebnisse für alle sichtbar.",
    "Das Daily-Market-Portfolio verspricht keine garantierten Renditen. Seine Aufgabe ist es, Monat für Monat und öffentlich zu zeigen, wie eine disziplinierte Strategie aussieht, die auf Markttrends statt auf Emotionen setzt.",
    "Daily Market Portfolio — Following the Trend, in Plain Sight.")),
 ],
 "signals": [("BUY", "Eine Chance, die für eine Kaufposition spricht."), ("SELL", "Eine Chance, die für eine Verkaufsposition spricht."),
             ("SKIP", "Keine Chance, die die Auswahlkriterien erfüllt.")],
 "sig_title": "Ein intuitives Signalsystem",
 "disc": "Die Informationen auf dieser Seite dienen der Information und Bildung und sind keine Anlageberatung oder Empfehlung zum Kauf oder Verkauf von Finanzinstrumenten. Der Handel mit Finanzinstrumenten, insbesondere mit Hebelprodukten, ist mit einem hohen Risiko des Kapitalverlusts verbunden. Frühere Ergebnisse sind keine Garantie für künftige Ergebnisse.",
 "foot": '<a href="./?lang=de">Zurück zum Bericht</a> · <a href="ueber-uns.html">Über uns</a> · <a href="genauigkeit.html">Trefferquote</a> · <a href="agb.html">AGB</a> · <a href="datenschutz.html">Datenschutz</a> · <a href="impressum.html">Impressum</a> · <a href="mailto:contact@dailymarketlab.com">Kontakt</a> · <a href="products.html" lang="en" hreflang="en">English</a> · <a href="produse.html" lang="ro" hreflang="ro">Română</a>',
 "res": {"h": "Ergebnisse für Anleger", "per": "Das auf NAGA kopierte Odyssey-Konto · alle Trades seit 1. September 2026",
  "kpi": [("…", "Rendite seit 1. September"), ("…", "Gewinn-Trades"), ("…", "maximaler Rückgang"), ("…", "Monate im Gewinn")],
  "note": "Stündlich automatisch berechnet aus allen geschlossenen Trades des auf NAGA kopierten Kontos: der Odyssey-Roboter auf den DAX sowie manuell oder von anderen Robotern eröffnete Trades, da das gesamte Konto kopiert wird. Ein Anleger, der über NAGA kopiert, kann leicht abweichende Ergebnisse haben (Gewinnbeteiligung, Einstiegszeitpunkt). Frühere Ergebnisse sind keine Garantie für künftige.",
  "pdf": "Anlegerpräsentation (PDF, Rumänisch)"},
 "pdf": "Broschüre herunterladen (PDF, Rumänisch)",
 "naga_cta": "Odyssey auf NAGA kopieren →",
 "naga_pf": "Auf NAGA handeln →",
 "naga_note": "Affiliate-Link: Daily Market kann eine Provision von NAGA erhalten, wenn Sie über diesen Link ein Konto eröffnen. "
              "CFDs sind komplexe Instrumente und gehen wegen der Hebelwirkung mit einem hohen Risiko schneller Geldverluste einher. "
              "Die meisten Kleinanlegerkonten verlieren beim Handel mit CFDs Geld. Überlegen Sie, ob Sie verstehen, wie CFDs funktionieren, "
              "und ob Sie es sich leisten können, das hohe Risiko einzugehen, Ihr Geld zu verlieren.",
},
}

CSS = """
:root{--bg:#EEF1F5;--card:#fff;--ink:#13223A;--muted:#5A6B82;--line:#D5DCE6;--soft:#f6f7fb}
@media (prefers-color-scheme:dark){:root:not([data-theme="light"]){--bg:#0C1420;--card:#131F31;--ink:#E7EDF5;--muted:#93A3B8;--line:#24344C;--soft:#1a2940}}
:root[data-theme="dark"]{--bg:#0C1420;--card:#131F31;--ink:#E7EDF5;--muted:#93A3B8;--line:#24344C;--soft:#1a2940}
*{box-sizing:border-box}
body{margin:0;background:var(--bg);color:var(--ink);font-family:'Archivo',-apple-system,Segoe UI,Arial,sans-serif;font-size:16px;line-height:1.6}
header{background:#13223A}
header a{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;font-size:21px;font-stretch:125%;
  max-width:980px;margin:0 auto;padding:12px 16px;width:100%}
.top{background:radial-gradient(120% 90% at 85% 0%,#2a4670 0%,#13223A 55%,#0b1524 100%);color:#fff;position:relative;overflow:hidden}
.top .in{max-width:980px;margin:0 auto;padding:44px 16px 52px;position:relative}
.top .bars{position:absolute;right:24px;bottom:-6px;display:flex;align-items:flex-end;gap:16px;opacity:.85}
.top .bars i{display:block;width:34px;border-radius:8px 8px 0 0;background:linear-gradient(#E7BE6A,#B7791F)}
.top h1{font-size:clamp(34px,6vw,54px);line-height:1.05;margin:0;font-stretch:80%;letter-spacing:-.5px}
.top h1 span{color:#E7BE6A}
.top p{color:#C9D5E6;font-size:17px;max-width:56ch;margin:14px 0 0;position:relative}
.jump{display:flex;gap:10px;flex-wrap:wrap;margin-top:24px;position:relative}
.jump a{color:#fff;text-decoration:none;font-weight:700;font-size:14px;padding:8px 14px;border-radius:999px;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.07)}
.jump a:hover{background:rgba(255,255,255,.15)}
main{max-width:980px;margin:0 auto;padding:28px 16px 40px;display:grid;gap:28px}
.prod{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;scroll-margin-top:16px}
.hero{color:#fff;padding:28px 28px 30px;position:relative}
.hero .tag{display:inline-block;font-size:11px;letter-spacing:1.8px;text-transform:uppercase;font-weight:700;padding:5px 12px;border-radius:99px;
  background:rgba(255,255,255,.16);border:1px solid rgba(255,255,255,.3)}
.hero h2{font-size:clamp(32px,6vw,50px);line-height:1;margin:18px 0 8px;font-weight:800;letter-spacing:-1px;font-stretch:90%;max-width:calc(100% - 120px)}
.hero .sub{font-size:17px;font-weight:600;opacity:.95}
.hero .em{position:absolute;right:28px;bottom:-34px;width:104px;height:104px;border-radius:26px;background:#fff;display:flex;align-items:center;
  justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.22)}
.hero .em svg{width:68px;height:68px}
.body{padding:30px 28px 28px}
.intro p{margin:0 0 10px;max-width:70ch;font-size:16.5px}
.grid{display:grid;grid-template-columns:1fr 1fr;gap:18px 28px;margin-top:18px}
.feat h3{font-size:16px;margin:0 0 4px;display:flex;gap:9px;align-items:center}
.feat h3 i{width:10px;height:10px;border-radius:3px;flex:0 0 auto}
.feat p{margin:0;color:var(--muted);font-size:15px}
.feat.wide{grid-column:1/3}
.sig{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:8px 0 10px}
.sig div{background:var(--soft);border-radius:12px;padding:12px;font-size:14px;color:var(--muted)}
.sig b{display:block;font-size:17px;margin-bottom:2px}
.adv{margin-top:24px;border-radius:14px;padding:22px 24px;color:#fff}
.adv .k{font-size:11px;letter-spacing:1.8px;text-transform:uppercase;font-weight:700;opacity:.85}
.adv .t{font-size:clamp(19px,3vw,23px);font-weight:800;margin-top:4px;line-height:1.25}
.adv p{margin:8px 0 0;opacity:.93;font-size:15px}
.adv .s{font-style:italic;font-weight:600;margin-top:10px;opacity:.95}
.cta{display:flex;gap:10px;flex-wrap:wrap;margin-top:18px}
.cta a{display:inline-block;text-decoration:none;font-weight:700;font-size:15px;padding:11px 18px;border-radius:10px;color:#fff}
.athena .hero,.athena .adv,.athena .cta a{background:linear-gradient(135deg,#3b1f78 0%,#5b3fc4 60%,#8a6cf0 100%)} .athena i{background:#6d4fe0}
.cta a.naga{background:#D9A441!important;color:#13223A!important;font-weight:800}
.aff{font-size:12px;line-height:1.55;color:#6b7280;margin:12px 0 0;max-width:72ch}
.odyssey .hero,.odyssey .adv,.odyssey .cta a{background:linear-gradient(135deg,#053b4a 0%,#0b6e80 60%,#1fb3b0 100%)} .odyssey i{background:#0e9aa0}
.portfolio .hero{background:linear-gradient(135deg,#13223A 0%,#2a4670 55%,#B7791F 140%)}
.portfolio .adv,.portfolio .cta a{background:linear-gradient(135deg,#13223A,#2a4670)} .portfolio i{background:#D9A441}
.res{margin-top:24px;background:var(--soft);border-radius:14px;padding:20px 22px}
.res h3{margin:0;font-size:18px}
.res .per{color:var(--muted);font-size:13px;margin:2px 0 14px}
.kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:10px}
.kpi div{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:12px 14px;font-size:13px;color:var(--muted)}
.kpi b{display:block;font-size:24px;line-height:1.2;color:#0e9aa0;font-weight:800}
.res .note{color:var(--muted);font-size:12.5px;margin:12px 0 0;max-width:none}
.cta a.alt{background:var(--card)!important;color:var(--ink);border:1px solid var(--line)}
.askf{margin-top:14px;background:var(--soft);border:1px solid var(--line);border-radius:14px;padding:16px 18px;display:grid;gap:10px;max-width:560px}
.askf[hidden]{display:none}
.askf h4{margin:0;font-size:16px}
.askf label{display:grid;gap:4px;font-size:13px;color:var(--muted);font-weight:600}
.askf input,.askf textarea{font:inherit;font-size:15px;color:var(--ink);background:var(--card);border:1px solid var(--line);border-radius:10px;padding:10px 12px}
.askf textarea{min-height:90px;resize:vertical}
.askf .ck{display:flex;gap:8px;align-items:flex-start;font-weight:400;font-size:12.5px}
.askf .ck input{margin-top:2px}
.askf .hp{position:absolute;left:-5000px}
.askf button{justify-self:start;background:#13223A;color:#fff;border:0;border-radius:10px;font-weight:800;font-size:15px;padding:11px 20px;cursor:pointer}
.askf .msg{font-size:14px;font-weight:600}
.askf .msg.ok{color:#15803d}.askf .msg.err{color:#b91c1c}
.pdf{text-align:center}
.pdf a{display:inline-block;font-weight:700;color:var(--ink);text-decoration:none;border:1px solid var(--line);background:var(--card);padding:11px 20px;border-radius:10px}
.disc{color:var(--muted);font-size:13px;max-width:none}
footer{border-top:1px solid var(--line);color:var(--muted);font-size:13px}
footer div{max-width:980px;margin:0 auto;padding:18px 16px 32px}
footer a{color:inherit}
@media (max-width:640px){
  .grid,.sig{grid-template-columns:1fr}.feat.wide{grid-column:auto}
  .kpi{grid-template-columns:1fr 1fr}
  .hero{padding:22px 18px 26px}.body{padding:26px 18px 22px}
  .hero .em{width:76px;height:76px;border-radius:20px;right:18px;bottom:-26px}.hero .em svg{width:48px;height:48px}
  .hero h2{max-width:calc(100% - 80px)}
  .top .bars{opacity:.35}
}
"""


ODY_JS = r"""<script>
// Statisticile Odyssey, live din baza de date (contul real, actualizat din ora in ora de serviciul din MT5)
(function () {
  var lang = "{lang}", dec = function (v, n) { var x = Math.abs(v).toFixed(n); return lang === "en" ? x : x.replace(".", ","); };
  var pct = function (v) { return (v > 0 ? "+" : v < 0 ? "−" : "") + dec(v, 1) + (lang === "de" ? " %" : "%"); };
  fetch("https://atlxahrvzhzrzfhmwwen.supabase.co/rest/v1/rpc/odyssey_stats", {method: "POST", headers: {"apikey": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImF0bHhhaHJ2emh6cnpmaG13d2VuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTI0ODk2MTUsImV4cCI6MjEwODA2NTYxNX0.1lOoTQP6CYoT-qDg2oGx6EbtJP9ag2CaCxmV3Bj3DhQ", "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6ImF0bHhhaHJ2emh6cnpmaG13d2VuIiwicm9sZSI6ImFub24iLCJpYXQiOjE3OTI0ODk2MTUsImV4cCI6MjEwODA2NTYxNX0.1lOoTQP6CYoT-qDg2oGx6EbtJP9ag2CaCxmV3Bj3DhQ",
    "Content-Type": "application/json"}, body: "{}"}).then(function (r) { return r.json(); }).then(function (d) {
    if (!d || d.closed == null) return;
    var set = function (i, t) { var e = document.getElementById("ok" + i); if (e) e.textContent = t; };
    var mon = d.monthly || [], up = mon.filter(function (m) { return m.pct > 0; }).length;
    set(0, pct(d.ret_pct));
    set(1, d.win_pct + (lang === "de" ? " %" : "%"));
    set(2, pct(d.maxdd_pct));
    set(3, up + (lang === "ro" ? " din " : lang === "de" ? " von " : " of ") + mon.length);
    var per = document.querySelector(".res .per");
    if (per && d.updated) {
      var dt = new Date(d.updated).toLocaleDateString(lang === "ro" ? "ro-RO" : lang === "de" ? "de-DE" : "en-GB", {day: "numeric", month: "long"});
      per.textContent += " · " + d.closed + (lang === "ro" ? " tranzacții · actualizat " : lang === "de" ? " Trades · aktualisiert am " : " trades · updated ") + dt;
    }
  }).catch(function () {});
})();
</script>"""


FORM_T = {
    "ro": dict(h="Cere detalii despre {p}", name="Nume", email="Email *", phone="Telefon (opțional)", msg="Mesaj (opțional)",
               ck="Sunt de acord ca Daily Market să folosească datele de mai sus doar ca să îmi răspundă la această cerere.",
               send="Trimite", ok="Mulțumim! Am primit cererea și îți răspundem pe email în cel mult 2 zile lucrătoare.",
               err_email="Scrie o adresă de email validă.", err_ck="Bifează acordul ca să-ți putem răspunde.",
               err="Nu am putut trimite cererea. Încearcă din nou peste câteva minute sau scrie-ne la contact@dailymarketlab.com."),
    "en": dict(h="Ask for details about {p}", name="Name", email="Email *", phone="Phone (optional)", msg="Message (optional)",
               ck="I agree that Daily Market may use the details above only to reply to this request.",
               send="Send", ok="Thank you! We have received your request and will reply by email within 2 working days.",
               err_email="Please enter a valid email address.", err_ck="Please tick the consent box so we can reply.",
               err="We could not send your request. Please try again in a few minutes or write to contact@dailymarketlab.com."),
    "de": dict(h="Details zu {p} anfragen", name="Name", email="E-Mail *", phone="Telefon (optional)", msg="Nachricht (optional)",
               ck="Ich bin einverstanden, dass Daily Market die obigen Angaben nur zur Beantwortung dieser Anfrage verwendet.",
               send="Senden", ok="Vielen Dank! Wir haben Ihre Anfrage erhalten und antworten innerhalb von 2 Werktagen per E-Mail.",
               err_email="Bitte geben Sie eine gültige E-Mail-Adresse ein.", err_ck="Bitte setzen Sie das Häkchen, damit wir antworten können.",
               err="Die Anfrage konnte nicht gesendet werden. Bitte versuchen Sie es in ein paar Minuten erneut oder schreiben Sie an contact@dailymarketlab.com."),
}
PNAME = {"odyssey": "Odyssey", "athena": "Athena"}


def ask_form(key: str, lang: str) -> str:
    f = FORM_T[lang]
    return (f'<form class="askf" id="ask-{key}" data-p="{key}" data-lang="{lang}" novalidate hidden>'
            f'<h4>{f["h"].format(p=PNAME.get(key, key))}</h4>'
            f'<label>{f["name"]}<input name="name" autocomplete="name" maxlength="120"></label>'
            f'<label>{f["email"]}<input name="email" type="email" autocomplete="email" required maxlength="200"></label>'
            f'<label>{f["phone"]}<input name="phone" type="tel" autocomplete="tel" maxlength="40"></label>'
            f'<label>{f["msg"]}<textarea name="message" maxlength="2000"></textarea></label>'
            f'<input class="hp" name="website" tabindex="-1" autocomplete="off" aria-hidden="true">'
            f'<label class="ck"><input type="checkbox" name="consent"> <span>{f["ck"]}</span></label>'
            f'<button type="submit">{f["send"]}</button><div class="msg" role="status"></div>'
            f'<script type="application/json" class="t">{{"ok":"{f["ok"]}","err_email":"{f["err_email"]}","err_ck":"{f["err_ck"]}","err":"{f["err"]}"}}</script></form>')


ASK_JS = r"""<script>
// Formularul "Cere detalii": se deschide la clic, trimite cererea catre Daily Market (functia contact)
(function () {
  document.querySelectorAll("a.ask").forEach(function (a) {
    a.addEventListener("click", function (ev) {
      ev.preventDefault();
      var f = document.getElementById("ask-" + a.getAttribute("data-p")); if (!f) return;
      f.hidden = !f.hidden; if (!f.hidden) { var i = f.querySelector("input[name=name]"); if (i) i.focus(); }
    });
  });
  if (location.hash.indexOf("#ask-") === 0) { var f0 = document.getElementById(location.hash.slice(1)); if (f0) f0.hidden = false; }
  document.querySelectorAll("form.askf").forEach(function (f) {
    var T = JSON.parse(f.querySelector("script.t").textContent), m = f.querySelector(".msg"), b = f.querySelector("button");
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var v = function (n) { return (f.elements[n].value || "").trim(); };
      var say = function (t, ok) { m.textContent = t; m.className = "msg " + (ok ? "ok" : "err"); };
      if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v("email"))) return say(T.err_email);
      if (!f.elements.consent.checked) return say(T.err_ck);
      b.disabled = true;
      fetch("https://atlxahrvzhzrzfhmwwen.supabase.co/functions/v1/contact", {method: "POST", headers: {"Content-Type": "application/json"},
        body: JSON.stringify({product: f.getAttribute("data-p"), lang: f.getAttribute("data-lang"), name: v("name"), email: v("email"),
          phone: v("phone"), message: v("message"), website: v("website"), consent: true})})
        .then(function (r) { return r.json().catch(function () { return {}; }); })
        .then(function (d) { if (d && d.ok) { say(T.ok, true); f.querySelectorAll("input,textarea,button").forEach(function (e) { e.disabled = true; }); }
                             else { say(T.err); b.disabled = false; } })
        .catch(function () { say(T.err); b.disabled = false; });
    });
  });
})();
</script>"""


def page(lang: str) -> str:
    t = T[lang]
    secs, jump = [], []
    for key, tag, name, sub, intro, feats, adv in sorted(t["products"], key=lambda x: x[0] == "athena"):   # Athena ultima
        jump.append(f'<a href="#{key}">{name.title() if key != "portfolio" else name.split()[0].title() if lang == "ro" else "Portfolio"}</a>')
        fh = []
        for h, p in feats:
            if h == "SIGNALS":
                cols = {"BUY": "#15803d", "SELL": "#c2362f", "SKIP": "#6b7280"}
                sig = "".join(f'<div><b style="color:{cols[k]}">{k}</b>{v}</div>' for k, v in t["signals"])
                fh.append(f'<div class="feat wide"><h3><i></i>{t["sig_title"]}</h3><div class="sig">{sig}</div><p>{p}</p></div>')
            else:
                wide = " wide" if (feats.index((h, p)) == len(feats) - 1 and len(feats) % 2 == 1) else ""
                fh.append(f'<div class="feat{wide}"><h3><i></i>{h}</h3><p>{p}</p></div>')
        if key == "portfolio":
            cta = (f'<a href="{t["pf_url"]}">{t["cta_pf"]}</a>'
                   f'<a class="naga" href="{NAGA_URL}" target="_blank" rel="sponsored noopener">{t["naga_pf"]}</a>')
        else:
            cta = f'<a href="#ask-{key}" class="ask" data-p="{key}">{t["cta_contact"]}</a>'
        res = ""
        if key == "odyssey":
            r = t["res"]
            kp = "".join(f'<div><b id="ok{i}">{v}</b>{lbl}</div>' for i, (v, lbl) in enumerate(r["kpi"]))
            res = f'<div class="res"><h3>{r["h"]}</h3><p class="per">{r["per"]}</p><div class="kpi">{kp}</div><p class="note">{r["note"]}</p></div>'
            cta = f'<a class="naga" href="{NAGA_URL}" target="_blank" rel="sponsored noopener">{t["naga_cta"]}</a>' + cta
        secs.append(f"""<section class="prod {key}" id="{key}">
<div class="hero"><span class="tag">{tag}</span><h2>{name}</h2><div class="sub">{sub}</div><div class="em">{EMBLEM[key]}</div></div>
<div class="body"><div class="intro">{''.join(f'<p>{x}</p>' for x in intro)}</div>
<div class="grid">{''.join(fh)}</div>
{res}
<div class="adv"><div class="k">{adv[0]}</div><div class="t">{adv[1]}</div><p>{adv[2]}</p><div class="s">{adv[3]}</div></div>
<div class="cta">{cta}</div>{ask_form(key, lang) if key != "portfolio" else ""}{f'<p class="aff">{t["naga_note"]}</p>' if key in ("odyssey", "portfolio") else ""}</div></section>""")
    other = "en" if lang == "ro" else "ro"
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t["title"]}</title>
<meta name="description" content="{t["desc"]}">
<link rel="canonical" href="https://dailymarketlab.com/{t["file"]}">
<link rel="alternate" hreflang="ro" href="https://dailymarketlab.com/produse.html">
<link rel="alternate" hreflang="en" href="https://dailymarketlab.com/products.html">
<link rel="alternate" hreflang="de" href="https://dailymarketlab.com/produkte.html">
<meta property="og:title" content="{t["title"]}"><meta property="og:description" content="{t["desc"]}">
<meta property="og:image" content="https://dailymarketlab.com/og.png">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,400..800&display=swap" rel="stylesheet">
<style>{CSS}</style>
<script src="/ga.js" defer></script>
</head>
<body>
{menu_header(lang, PAGES["products"], "products")}
<div class="top"><div class="bars"><i style="height:70px"></i><i style="height:120px"></i><i style="height:46px"></i></div>
<div class="in"><h1>{t["h1"]}</h1><p>{t["lead"]}</p><div class="jump">{''.join(jump)}</div></div></div>
<main>
{''.join(secs)}
<div class="pdf"><a href="Daily-Market-Produse.pdf" download>⬇ {t["pdf"]}</a></div>
<p class="disc">{t["disc"]}</p>
</main>
<footer><div>{t["foot"]}</div></footer>
{ODY_JS.replace("{lang}", lang)}{ASK_JS}
</body>
</html>
"""


if __name__ == "__main__":
    here = Path(__file__).resolve().parent
    for lg in ("ro", "en", "de"):
        (here / T[lg]["file"]).write_text(page(lg), encoding="utf-8")
        print("scris", T[lg]["file"])
