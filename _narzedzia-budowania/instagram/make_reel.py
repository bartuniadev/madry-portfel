# usage: python3 make_reel.py <frames_dir> <set> <n_slides> <out.mp4>
# 1080x1920 frames -> vertical video: slow zoom on each slide, slide-left transitions, green progress bar.
import subprocess, sys
fdir, name, n, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
hold, fade, fps = 3.2, 0.5, 30
durs = [hold + fade + (1.5 if i == n - 1 else 0) for i in range(n)]
total = round(hold * (n - 1) + durs[-1], 3)
args = ['ffmpeg', '-y', '-loglevel', 'error']
for i in range(n):
    args += ['-loop', '1', '-t', f'{durs[i]}', '-framerate', str(fps), '-i', f'{fdir}/{name}-{i + 1}.png']
args += ['-f', 'lavfi', '-i', f'color=c=0x3ad889:s=1080x10:r={fps}:d={total}']
f = []
for i in range(n):
    frames = int(durs[i] * fps)
    # upscale first so the slow zoom stays smooth, then zoom from 1.0 to ~1.035 around the centre
    f.append(f'[{i}:v]scale=2160:3840,zoompan=z=\'1+0.035*on/{frames}\':x=\'iw/2-(iw/zoom/2)\':y=\'ih/2-(ih/zoom/2)\':d={frames}:s=1080x1920:fps={fps},setsar=1,format=yuv420p[v{i}]')
prev = 'v0'
for i in range(1, n):
    f.append(f'[{prev}][v{i}]xfade=transition=slideleft:duration={fade}:offset={round(i * hold, 3)}[x{i}]')
    prev = f'x{i}'
f.append(f"[{prev}][{n}:v]overlay=x='-W+W*t/{total}':y=H-10:eval=frame:shortest=1[out]")
args += ['-filter_complex', ';'.join(f), '-map', '[out]', '-c:v', 'libx264', '-preset', 'medium', '-crf', '21', '-pix_fmt', 'yuv420p', '-r', str(fps), '-movflags', '+faststart', out]
subprocess.run(args, check=True)
print(out, total)
