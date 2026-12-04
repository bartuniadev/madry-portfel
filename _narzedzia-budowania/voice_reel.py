# Vertical video (1080x1920) with narration, slides timed to the voice.
#   python3 voice_reel.py <frames_dir> <set> <out.mp4> --voice recording.m4a   (your own recording)
#   python3 voice_reel.py <frames_dir> <set> <out.mp4> --tts <model.onnx>      (text-to-speech from lektor.json)
# Own recording: read the slide texts from lektor.json with a ~1 s pause between slides. The audio is cleaned
# (high-pass, noise reduction, compression, loudness -16 LUFS), leading/trailing silence is trimmed, and the
# slide changes are placed in the longest pauses. If the pauses cannot be found, slides are timed by text length.
import json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
FPS, FADE, TAIL, LEAD = 30, 0.4, 1.2, 0.25
SCRIPTS = json.load(open(os.path.join(HERE, 'lektor.json')))


def run(args):
    return subprocess.run(args, check=True, capture_output=True, text=True)


def dur(path):
    return float(run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', path]).stdout.strip())


CLEAN = ('highpass=f=80,afftdn=nf=-25,acompressor=threshold=-20dB:ratio=3:attack=5:release=120:makeup=2,'
         'silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.1,areverse,'
         'silenceremove=start_periods=1:start_threshold=-42dB:start_silence=0.25,areverse,'
         'loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000')


def own_voice(src, n, words, tmp):
    clean = os.path.join(tmp, 'clean.wav')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-ac', '1', '-af', CLEAN, clean])
    total = dur(clean)
    det = subprocess.run(['ffmpeg', '-i', clean, '-af', 'silencedetect=noise=-38dB:d=0.45', '-f', 'null', '-'], capture_output=True, text=True).stderr
    starts = [float(x) for x in re.findall(r'silence_start: ([\d.]+)', det)]
    ends = [float(x) for x in re.findall(r'silence_end: ([\d.]+)', det)]
    gaps = [(e - s, (s + e) / 2) for s, e in zip(starts, ends) if 0.3 < s and e < total - 0.3]
    if len(gaps) >= n - 1:
        cuts = sorted(m for _, m in sorted(gaps, reverse=True)[:n - 1])
        how = f'pauzy w nagraniu ({len(gaps)} znalezionych)'
    else:   # fall back to text length
        acc, cuts = 0, []
        for w in words[:-1]:
            acc += w
            cuts.append(total * acc / sum(words))
        how = f'długość tekstu (znaleziono tylko {len(gaps)} pauz z {n - 1})'
    bounds = [0] + cuts + [total]
    seg = [bounds[i + 1] - bounds[i] for i in range(n)]
    audio = os.path.join(tmp, 'voice.wav')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', clean, '-af', f'adelay={int(LEAD * 1000)},apad=pad_dur={TAIL}', audio])
    seg[0] += LEAD
    return audio, seg, how


def tts(model, lines, tmp):
    parts, seg = [], []
    for i, text in enumerate(lines):
        raw = os.path.join(tmp, f'l{i}.wav')
        subprocess.run([sys.executable, '-m', 'piper', '-m', model, '-f', raw], input=text, text=True, check=True, capture_output=True)
        wav = os.path.join(tmp, f'n{i}.wav')
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', raw, '-af', 'aresample=48000,apad=pad_dur=0.55', '-ac', '1', wav])
        parts.append(wav)
        seg.append(dur(wav))
    lst = os.path.join(tmp, 'list.txt')
    open(lst, 'w').write(''.join(f"file '{p}'\n" for p in parts))
    joined = os.path.join(tmp, 'joined.wav')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-c', 'copy', joined])
    audio = os.path.join(tmp, 'voice.wav')
    run(['ffmpeg', '-y', '-loglevel', 'error', '-i', joined, '-af', f'adelay={int(LEAD * 1000)},apad=pad_dur={TAIL},loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000', audio])
    seg[0] += LEAD
    return audio, seg, 'długość nagranych zdań'


def video(frames, name, seg, out_noaudio):
    n = len(seg)
    seg = [max(s, 1.6) for s in seg]
    total = sum(seg) + TAIL
    clips = [seg[i] + FADE for i in range(n - 1)] + [seg[-1] + TAIL]
    args = ['ffmpeg', '-y', '-loglevel', 'error']
    for i in range(n):
        args += ['-loop', '1', '-t', f'{clips[i]:.3f}', '-framerate', str(FPS), '-i', f'{frames}/{name}-{i + 1}.png']
    args += ['-f', 'lavfi', '-i', f'color=c=0x3ad889:s=1080x10:r={FPS}:d={total:.3f}']
    f = []
    for i in range(n):
        fr = int(clips[i] * FPS)
        f.append(f"[{i}:v]scale=2160:3840,zoompan=z='1+0.035*on/{fr}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d={fr}:s=1080x1920:fps={FPS},setsar=1,format=yuv420p[v{i}]")
    prev, off = 'v0', 0.0
    for i in range(1, n):
        off += seg[i - 1]
        f.append(f'[{prev}][v{i}]xfade=transition=slideleft:duration={FADE}:offset={off:.3f}[x{i}]')
        prev = f'x{i}'
    f.append(f"[{prev}][{n}:v]overlay=x='-W+W*t/{total:.3f}':y=H-10:eval=frame:shortest=1[out]")
    args += ['-filter_complex', ';'.join(f), '-map', '[out]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', str(FPS), out_noaudio]
    run(args)
    return total


def main():
    frames, name, out = sys.argv[1], sys.argv[2], sys.argv[3]
    mode, src = sys.argv[4], sys.argv[5]
    lines = SCRIPTS[name]
    n = len(lines)
    with tempfile.TemporaryDirectory() as tmp:
        if mode == '--voice':
            audio, seg, how = own_voice(src, n, [len(l.split()) for l in lines], tmp)
        else:
            audio, seg, how = tts(src, lines, tmp)
        silent = os.path.join(tmp, 'v.mp4')
        total = video(frames, name, seg, silent)
        run(['ffmpeg', '-y', '-loglevel', 'error', '-i', silent, '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'copy',
             '-c:a', 'aac', '-b:a', '160k', '-t', f'{total:.3f}', '-movflags', '+faststart', out])
    print(f'{out}: {total:.1f} s, slajdy: ' + ', '.join(f'{s:.1f}' for s in seg) + f' s — podział według: {how}')


if __name__ == '__main__':
    main()
