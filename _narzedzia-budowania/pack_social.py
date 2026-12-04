# Packs ready-to-post social media material into two ZIPs (one folder per post, captions as .txt):
#   instagram-posty.zip  — carousel slides (JPG) + Instagram caption + Reel (MP4) + Reel caption
#   youtube-shorts.zip   — Shorts (MP4, "link w opisie") + title and description with clickable links
import os, re, sys, zipfile
from PIL import Image

S = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, S)
from social_data import BASE, PREFIX, ORDER, REEL_IG, SHORT_YT
md = open(S + '/karuzele/opisy-postow.md').read()

def ig_caption(prefix):
    i = md.index('## ' + prefix)
    j = md.find('\n## ', i + 3)
    block = md[i:j if j > 0 else len(md)]
    m = re.search(r'### Instagram\n((?:>.*\n?)+)', block)
    return '\n'.join(l[2:] if l.startswith('> ') else '' for l in m.group(1).rstrip('\n').split('\n')).strip()


def safe(name):
    return re.sub(r'[^0-9A-Za-ząćęłńóśźżĄĆĘŁŃÓŚŹŻ —-]', '', name).strip().replace(' ', '-').replace('—', '-')


out_dir = sys.argv[1] if len(sys.argv) > 1 else S
ig_zip = zipfile.ZipFile(out_dir + '/instagram-posty.zip', 'w', zipfile.ZIP_DEFLATED)
yt_zip = zipfile.ZipFile(out_dir + '/youtube-shorts.zip', 'w', zipfile.ZIP_DEFLATED)
readme_ig = ['Posty na Instagram — Mądry Portfel', '', 'Każdy folder to jeden post: slajdy (karuzela, w tej kolejności), opis do wklejenia i Reel (ten sam temat jako film).',
             'Do Reelsów dodaj modną muzykę z biblioteki Instagrama. Link w bio: ' + BASE + 'linki.html', '']
readme_yt = ['YouTube Shorts — Mądry Portfel', '', 'Każdy plik MP4 ma obok tytuł i opis (linki w opisach na YouTube są klikalne). Muzykę dodasz w aplikacji YouTube.', '']
for k, (sid, name, when, link) in enumerate(ORDER, 1):
    folder = f'{k:02d}-{safe(name)}'
    n = 1
    while os.path.exists(S + f'/karuzele/{sid}-{n}.png'):
        tmp = S + f'/_slide.jpg'
        Image.open(S + f'/karuzele/{sid}-{n}.png').convert('RGB').save(tmp, quality=92)
        ig_zip.write(tmp, f'{folder}/slajd-{n}.jpg')
        n += 1
    ig_zip.writestr(f'{folder}/opis-posta.txt', ig_caption(PREFIX[sid]) + '\n')
    ig_zip.write(S + f'/ig/reel-{sid}.mp4', f'{folder}/reel.mp4')
    ig_zip.writestr(f'{folder}/opis-reela.txt', REEL_IG[sid] + '\n')
    readme_ig.append(f'{folder}: {n - 1} slajdów — kiedy: {when}')
    t, d = SHORT_YT[sid]
    yt_zip.write(S + f'/ig/yt/short-{sid}.mp4', f'{k:02d}-{safe(name)}.mp4')
    yt_zip.writestr(f'{k:02d}-{safe(name)}.txt', 'TYTUŁ:\n' + t + '\n\nOPIS:\n' + d + '\n')
    readme_yt.append(f'{k:02d}-{safe(name)}.mp4 — kiedy: {when}')
ig_zip.writestr('00-CZYTAJ-MNIE.txt', '\n'.join(readme_ig) + '\n')
yt_zip.writestr('00-CZYTAJ-MNIE.txt', '\n'.join(readme_yt) + '\n')
ig_zip.close(); yt_zip.close()
if os.path.exists(S + '/_slide.jpg'):
    os.remove(S + '/_slide.jpg')
print('zips written to', out_dir)
