# Builds youtube.html (noindex): YouTube channel setup, four Shorts (the Instagram Reels) with titles and
# descriptions containing clickable links, and the weekly plan for Instagram + YouTube (one topic a week).
import html, json, os, re, shutil

S = os.path.dirname(os.path.abspath(__file__))
ROOT = '/home/user/madry-portfel/'
BASE = 'https://bartuniadev.github.io/madry-portfel/'
e = lambda s: html.escape(s, quote=True)
os.makedirs(ROOT + 'pliki/youtube', exist_ok=True)
shutil.copy(S + '/yt/baner-youtube.jpg', ROOT + 'pliki/youtube/baner-youtube.jpg')

CHANNEL_DESC = ('Mądry Portfel — finanse dla osób, które dopiero zaczynają zarabiać. Co tydzień jeden konkretny temat: ile zostaje z pensji, '
                'jak rozliczyć PIT, ile dostaniesz na L4, jak zaplanować urlop, od czego zacząć oszczędzanie i inwestowanie. '
                'Bez reklam, bez polecania banków za pieniądze — tylko liczby sprawdzone w źródłach urzędowych.\n\n'
                '17 darmowych kalkulatorów i 80 poradników: ' + BASE)
import sys
sys.path.insert(0, S)
from social_data import ORDER, SHORT_YT
SHORTS = [(sid, SHORT_YT[sid][0], SHORT_YT[sid][1]) for sid, *_ in ORDER]
for sid, *_ in ORDER:
    shutil.copy(S + f'/ig/yt/short-{sid}.mp4', ROOT + f'pliki/youtube/short-{sid}.mp4')
# one topic a week: (week, topic, Instagram, YouTube, site link, status)
WEEKS = [
    ('7–13 grudnia', 'Niedziele handlowe i zakupy przed świętami', 'Karuzela „Niedziele handlowe” + Reel', 'Short „Kiedy sklepy są otwarte?”', 'artykuly/niedziele-handlowe-2026-2027.html', 'gotowe'),
    ('14–20 grudnia', 'Premia świąteczna — ile z niej zostanie', 'Karuzela „Premia świąteczna”', 'Short „Ile zostanie z premii”', 'artykuly/premia-swiateczna-bony-ile-netto.html', 'gotowe'),
    ('21–27 grudnia', 'Ile godzin pracy kosztują prezenty', 'Karuzela „Ile godzin pracy”', 'Short „Ile godzin na smartfon”', 'narzedzia/ile-zarabiam-na-godzine.html', 'gotowe'),
    ('28 grudnia – 3 stycznia', 'Zmiany od 1 stycznia 2027', 'Karuzela „5 zmian w portfelu”', 'Short „5 zmian od 1 stycznia”', 'artykuly/zmiany-w-finansach-2027.html', 'gotowe'),
    ('4–10 stycznia', 'Postanowienia finansowe na 2027', 'Nowa karuzela', 'Pierwszy dłuższy odcinek (podcast, 5–7 min)', 'artykuly/postanowienia-finansowe-na-2027.html', 'przygotuję'),
    ('11–17 stycznia', 'Pierwsza wypłata w 2027 — ile na rękę', 'Nowa karuzela', 'Short + odcinek', 'artykuly/ile-na-reke-tabela-brutto-netto.html', 'przygotuję'),
    ('18–24 stycznia', 'PIT za 2026 — kiedy zwrot', 'Nowa karuzela', 'Short + odcinek', 'artykuly/pit-za-2026-jak-rozliczyc.html', 'przygotuję'),
    ('25–31 stycznia', 'Czy dobrze zarabiasz? Mediana GUS', 'Karuzela „Czy dobrze zarabiasz?”', 'Short + odcinek', 'narzedzia/czy-dobrze-zarabiam.html', 'karuzela gotowa'),
]

KIT = open(ROOT + 'udostepnij.html').read()
KIT_CSS = KIT.split('<style>\n', 1)[1].split('</style>', 1)[0]
COPY_JS = re.search(r'<script>\n\(function\(\)\{\n  function flash.*?</script>\n', KIT, re.S).group(0)
COPY_JS = COPY_JS.replace("new File([bl], p.split('/').pop(), {type: 'image/jpeg'})", "new File([bl], p.split('/').pop(), {type: b.getAttribute('data-type') || 'image/jpeg'})")
tpl = open(ROOT + 'o-nas.html').read()
head = tpl[:tpl.index('<main>')]
foot = tpl[tpl.index('</main>') + len('</main>'):]
head = re.sub(r'<title>.*?</title>', '<title>YouTube i plan tygodniowy | Mądry Portfel</title>', head)
head = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', head, flags=re.S)
head = re.sub(r'<meta (property="og:[^"]+"|name="twitter:[^"]+"|name="description") content="[^"]*">\n?', '', head)
head = re.sub(r'<link rel="canonical"[^>]*>\n?', '', head)
css = KIT_CSS + '''video{display:block;border-radius:12px;background:#000;margin:6px 0}
.banner{width:100%;height:auto;border-radius:10px;border:1px solid var(--border);display:block;margin:8px 0}
.avatar{width:72px;height:72px;border-radius:50%;vertical-align:middle}
#chdesc{width:100%;font:inherit;font-size:.9rem;padding:10px;border:1px solid var(--border);border-radius:10px;background:var(--bg);margin:6px 0}
.weeks{width:100%;border-collapse:collapse;font-size:.9rem}
.weeks th,.weeks td{border:1px solid var(--border);padding:8px;vertical-align:top}
.weeks td.st{white-space:nowrap;color:var(--accent-dark);font-weight:600}
@media (max-width:640px){.weeks{display:block;overflow-x:auto}}
'''
head = head.replace('</head>', '<meta name="robots" content="noindex, nofollow">\n<style>\n' + css + '</style>\n</head>', 1)

shorts = ''.join(f'''  <section class="kit-card">
    <h3>{e(t)}</h3>
    <video src="pliki/youtube/short-{sid}.mp4" controls playsinline muted preload="metadata" width="180" height="320"></video>
    <div class="row"><button type="button" class="btn primary share-files" data-files='{json.dumps([f"pliki/youtube/short-{sid}.mp4"])}' data-type="video/mp4" data-title="{e(t)}">Udostępnij film do YouTube</button> <a class="btn" href="pliki/youtube/short-{sid}.mp4" download>Pobierz MP4</a></div>
    <div class="cap"><div class="cap-head"><strong>Tytuł</strong><button type="button" class="copy" data-copy="st-{k}">Kopiuj</button></div><textarea id="st-{k}" readonly rows="2">{e(t)}</textarea></div>
    <div class="cap"><div class="cap-head"><strong>Opis (linki są klikalne)</strong><button type="button" class="copy" data-copy="sd-{k}">Kopiuj</button></div><textarea id="sd-{k}" readonly rows="6">{e(d)}</textarea></div>
  </section>
''' for k, (sid, t, d) in enumerate(SHORTS))
weeks = ''.join(f'<tr><td><strong>{e(w)}</strong></td><td>{e(tp)}<br><a href="{u}">strona →</a></td><td>{e(ig)}</td><td>{e(yt)}</td><td class="st">{e(st)}</td></tr>\n' for w, tp, ig, yt, u, st in WEEKS)

LEKTOR = json.load(open(S + '/lektor.json'))
lektor = ''.join(f'''    <div class="cap"><div class="cap-head"><strong>{e(name)}</strong><button type="button" class="copy" data-copy="lk-{k}">Kopiuj</button></div><textarea id="lk-{k}" readonly rows="7">{e(chr(10).join(LEKTOR[sid]).replace(chr(10), chr(10) + '— pauza —' + chr(10)))}</textarea></div>
''' for k, (sid, name, *_rest) in enumerate(ORDER))
main = f'''<main>
  <h1>YouTube i plan tygodniowy</h1>
  <p class="lead">Jeden temat tygodniowo, ten sam w trzech miejscach: karuzela na Instagramie, krótki film (Reel i YouTube Short — ten sam plik) i strona, do której prowadzą linki. Ta strona jest tylko dla Ciebie — nie ma jej w menu ani w wyszukiwarkach.</p>

  <section class="kit-step">
    <h2>Plan: jeden temat na tydzień</h2>
    <p>Rytm: <strong>wtorek</strong> — karuzela na Instagramie, <strong>czwartek</strong> — ten sam krótki film jako Reel i YouTube Short, <strong>niedziela</strong> — relacje (quiz albo ankieta). Od stycznia dokładamy raz w tygodniu dłuższy odcinek na YouTube (5–7 minut, jak podcast).</p>
    <table class="weeks"><thead><tr><th>Tydzień</th><th>Temat</th><th>Instagram</th><th>YouTube</th><th>Materiały</th></tr></thead><tbody>
{weeks}    </tbody></table>
  </section>

  <section class="kit-step">
    <h2>Załóż kanał na YouTube (10 minut)</h2>
    <ol>
      <li>Na koncie Google: <strong>Utwórz kanał</strong> → nazwa <button type="button" class="copy" data-copy-text="Mądry Portfel">Kopiuj: Mądry Portfel</button>, uchwyt: <code>@madryportfel</code> (albo <code>@madry.portfel</code>, jeśli zajęty).</li>
      <li><strong>Zdjęcie profilowe</strong> — to samo co na Instagramie: <a href="pliki/instagram/profilowe.jpg" target="_blank" rel="noopener"><img class="avatar" src="pliki/instagram/profilowe.jpg" alt="Zdjęcie profilowe" width="72" height="72"></a></li>
      <li><strong>Baner</strong> (2560 × 1440, napisy mieszczą się w bezpiecznym polu na telefonie i telewizorze): <a href="pliki/youtube/baner-youtube.jpg" target="_blank" rel="noopener"><img class="banner" src="pliki/youtube/baner-youtube.jpg" alt="Baner kanału" width="640" height="360" loading="lazy"></a></li>
      <li><strong>Opis kanału</strong>: <textarea id="chdesc" readonly rows="6">{e(CHANNEL_DESC)}</textarea> <button type="button" class="copy" data-copy="chdesc">Kopiuj opis</button></li>
      <li><strong>Linki na kanale</strong>: dodaj stronę <button type="button" class="copy" data-copy-text="{BASE}">Kopiuj adres strony</button> i swój Instagram.</li>
    </ol>
    <p>Na YouTube linki w opisach filmów są klikalne — to dlatego warto tam wrzucać te same filmy co na Instagram: każdy Short może prowadzić prosto do kalkulatora.</p>
  </section>

  <section class="kit-step" id="lektor">
    <h2>Nagraj lektora (5 minut na film)</h2>
    <ol>
      <li>Ciche pomieszczenie, telefon ok. 20 cm od ust, aplikacja Dyktafon.</li>
      <li>Jeden film = jedno nagranie. Przed pierwszym zdaniem odczekaj sekundę.</li>
      <li>Między slajdami (w miejscach „— pauza —”) zrób wyraźną pauzę ok. 1 sekundy — po niej przełączy się slajd.</li>
      <li>Pomyłka? Nagraj cały film jeszcze raz — to tylko pół minuty, a dłuższe pauzy muszą być tylko między slajdami.</li>
      <li>Wyślij plik w rozmowie z Claude i napisz, który to temat — wrócą gotowe filmy na Instagram i YouTube, z oczyszczonym dźwiękiem i slajdami w rytm Twojego głosu.</li>
    </ol>
{lektor}  </section>

  <h2>Shorts gotowe do wrzucenia</h2>
  <p>Pionowe filmy krótsze niż minuta, z dopiskiem „link w opisie” (wersje na Instagram mają „link w bio”). Wszystkie razem z tytułami i opisami są też w paczce ZIP, którą dostałeś w rozmowie. Muzykę dodasz w aplikacji YouTube.</p>
{shorts}</main>'''
open(ROOT + 'youtube.html', 'w').write(head + main + foot.replace('</body>', COPY_JS + '</body>', 1))
print('youtube.html written')
