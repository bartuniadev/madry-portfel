# Shared social media data: publishing order, Reel captions (Instagram) and Shorts titles/descriptions (YouTube).
BASE = 'https://bartuniadev.github.io/madry-portfel/'
PREFIX = {'start': 'Karuzela 6', 'godziny': 'Karuzela 7', 'l4': 'Karuzela 8', 'urlop': 'Karuzela 9', 'zarobki': 'Karuzela 1',
          'zmiany2027': 'Karuzela 2', 'premia': 'Karuzela 3', 'weekendy': 'Karuzela 4', 'niedziele': 'Karuzela 5'}
# order = publishing order; (id, folder name, when, link on the site)
ORDER = [
    ('start', 'Cześć, tu Mądry Portfel', 'pierwszy post — przypnij', ''),
    ('niedziele', 'Niedziele handlowe', 'do 6 grudnia', 'artykuly/niedziele-handlowe-2026-2027.html'),
    ('weekendy', 'Długie weekendy 2027', 'grudzień i początek stycznia', 'artykuly/dni-wolne-od-pracy-2027.html'),
    ('godziny', 'Ile godzin pracy kosztuje', 'w dowolnym momencie', 'narzedzia/ile-zarabiam-na-godzine.html'),
    ('zarobki', 'Czy dobrze zarabiasz', 'w dowolnym momencie', 'narzedzia/czy-dobrze-zarabiam.html'),
    ('premia', 'Premia świąteczna', '1–20 grudnia', 'artykuly/premia-swiateczna-bony-ile-netto.html'),
    ('l4', 'L4 — ile dostaniesz', 'w dowolnym momencie', 'narzedzia/kalkulator-l4.html'),
    ('urlop', 'Urlop 20 czy 26 dni', 'w dowolnym momencie', 'narzedzia/kalkulator-urlopu.html'),
    ('zmiany2027', 'Zmiany od 1 stycznia 2027', '20 grudnia – 10 stycznia', 'artykuly/zmiany-w-finansach-2027.html'),
]
REEL_IG = {
    'start': 'Finanse na starcie kariery — bez lania wody 💸 Kalkulatory i poradniki bez reklam — link w bio.\n\n#finanseosobiste #pieniądze #oszczędzanie #pierwszapraca',
    'niedziele': 'Grudzień w sklepach: niedziele handlowe 6, 13 i 20 grudnia, a od 24 do 27 grudnia duże sklepy zamknięte 🛒 Zapisz, żeby nie zapomnieć. Wszystkie daty na 2027 — link w bio.\n\n#niedzielahandlowa #święta #zakupy #wigilia',
    'weekendy': '28 dni wolnego za 11 dni urlopu — tak rozłóż wolne w 2027 🗓️ Zapisz i wyślij osobie, z którą planujesz wyjazdy. Pełny kalendarz — link w bio.\n\n#długiweekend #urlop #dniwolne2027 #podróże',
    'godziny': 'Ile godzin pracujesz na nowy smartfon? 📱 Przy 7000 zł brutto to 213 godzin. Policz swoje rzeczy — link w bio.\n\n#oszczędzanie #pieniądze #finanseosobiste',
    'zarobki': 'Połowa Polaków zarabia mniej niż 7550 zł brutto 👀 Sprawdź, ile procent zarabia mniej od Ciebie — link w bio.\n\n#zarobki #wynagrodzenie #gus #praca',
    'premia': 'Premia świąteczna: z 1000 zł brutto zostaje ok. 681 zł na rękę 🎁 Tabela premii i zasady ZFŚS — link w bio.\n\n#premia #święta #wynagrodzenie',
    'l4': 'Ile naprawdę dostaniesz na L4? Na rękę tracisz mniej, niż myślisz 👀 Kalkulator L4 — link w bio.\n\n#L4 #praca #wynagrodzenie',
    'urlop': '20 czy 26 dni urlopu? Studia liczą się do stażu jako 8 lat 🏖️ Kalkulator urlopu — link w bio.\n\n#urlop #praca #prawopracy',
    'zmiany2027': '5 zmian w Twoim portfelu od 1 stycznia 2027 — zapisz na styczeń 📌 Pełna lista — link w bio.\n\n#finanse #2027 #płacaminimalna #ike',
}
SHORT_YT = {
    'start': ('Finanse na starcie kariery — bez lania wody 💸 #shorts', '17 darmowych kalkulatorów i 80 poradników: ile na rękę, L4, nadgodziny, urlop, czy dobrze zarabiasz. Bez reklam i rejestracji:\n' + BASE + '\n\n#finanseosobiste #pieniądze #oszczędzanie'),
    'niedziele': ('Niedziele handlowe w grudniu 2026 — kiedy sklepy są otwarte? 🛒 #shorts', 'Niedziele handlowe 6, 13 i 20 grudnia, a od 24 do 27 grudnia duże sklepy zamknięte. Wszystkie daty na 2027 i licznik do najbliższej niedzieli handlowej:\n' + BASE + 'artykuly/niedziele-handlowe-2026-2027.html\n\n#niedzielahandlowa #święta #zakupy'),
    'weekendy': ('28 dni wolnego za 11 dni urlopu w 2027 🗓️ #shorts', 'Najlepsze długie weekendy 2027 i dokładne daty urlopu. Pełny kalendarz dni wolnych:\n' + BASE + 'artykuly/dni-wolne-od-pracy-2027.html\n\n#urlop #dniwolne2027 #długiweekend'),
    'godziny': ('Ile godzin pracujesz na nowy smartfon? 📱 #shorts', 'Przy pensji 7000 zł brutto smartfon za 6500 zł to 213 godzin pracy. Policz swoje rzeczy i swoją stawkę na godzinę:\n' + BASE + 'narzedzia/ile-zarabiam-na-godzine.html\n\n#oszczędzanie #pieniądze #finanseosobiste'),
    'zarobki': ('Połowa Polaków zarabia mniej niż 7550 zł brutto 👀 #shorts', 'Mediana płac GUS (maj 2026) i progi zarobków brutto i na rękę. Sprawdź, ile procent Polaków zarabia mniej od Ciebie:\n' + BASE + 'narzedzia/czy-dobrze-zarabiam.html\n\n#zarobki #wynagrodzenie #gus'),
    'premia': ('Premia świąteczna — ile z niej zostanie na rękę? 🎁 #shorts', 'Z 1000 zł brutto premii zostaje ok. 681 zł na rękę, a świadczenia z ZFŚS są bez podatku do 1000 zł rocznie. Tabela 500–5000 zł:\n' + BASE + 'artykuly/premia-swiateczna-bony-ile-netto.html\n\n#premia #święta #wynagrodzenie'),
    'l4': ('Ile naprawdę dostaniesz na L4? 🤒 #shorts', 'Chorobowe to 80% podstawy, ale na rękę tracisz mniej. Przy 7000 zł brutto 10 dni L4 to ok. 318 zł mniej. Darmowy kalkulator L4:\n' + BASE + 'narzedzia/kalkulator-l4.html\n\n#L4 #praca #wynagrodzenie'),
    'urlop': ('20 czy 26 dni urlopu? Studia liczą się do stażu 🏖️ #shorts', 'Ukończone studia to 8 lat stażu, więc 26 dni urlopu masz już po 2 latach pracy. Od 2026 r. liczą się też zlecenia i własna firma. Kalkulator urlopu:\n' + BASE + 'narzedzia/kalkulator-urlopu.html\n\n#urlop #praca #prawopracy'),
    'zmiany2027': ('5 zmian w Twoim portfelu od 1 stycznia 2027 #shorts', 'Płaca minimalna 4950 zł, nowe limity IKE i IKZE, konto OKI bez podatku Belki i więcej. Pełna lista z wyliczeniami:\n' + BASE + 'artykuly/zmiany-w-finansach-2027.html\n\n#finanse #2027 #płacaminimalna #ike'),
}

