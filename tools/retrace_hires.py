# -*- coding: utf-8 -*-
"""把剩余描摹件按其原始图稿做 3x 超采样重描，保持原尺寸显示。"""
import subprocess, io, os, re, sys, glob
from concurrent.futures import ProcessPoolExecutor

GIT = r"C:\Program Files\Git\cmd\git.exe"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(ROOT, 'assets')
SCALE = 3


def job(base):
    import vtracer
    from PIL import Image
    raw = subprocess.run([GIT, 'show', 'db81c41^:assets/%s.png' % base],
                         capture_output=True, cwd=ROOT).stdout
    im = Image.open(io.BytesIO(raw)).convert('L')
    W, H = im.size
    big = im.resize((W*SCALE, H*SCALE), Image.LANCZOS)
    q = big.point(lambda v: 0 if v < 75 else (60 if v < 125 else (130 if v < 180 else (205 if v < 236 else 255))))
    tmp_png = os.path.join(ROOT, 'tools', '_hq_in_%s.png' % base)
    tmp_svg = os.path.join(ROOT, 'tools', '_hq_out_%s.svg' % base)
    q.save(tmp_png)
    cfg = vtracer.Config(mode='spline', filter_speckle=3, color_precision=8,
                         layer_difference=8, corner_threshold=60, length_threshold=1.4,
                         path_precision=1, optimize=1)
    vtracer.convert_file(tmp_png, tmp_svg, cfg)
    t = open(tmp_svg, encoding='utf-8').read()
    t = re.sub(r'width="\d+" height="\d+"',
               'width="%d" height="%d" viewBox="0 0 %d %d"' % (W, H, W*SCALE, H*SCALE),
               t, count=1)
    out = os.path.join(ASSETS, base + '.svg')
    open(out, 'w', encoding='utf-8').write(t)
    for p in (tmp_png, tmp_svg):
        try: os.remove(p)
        except OSError: pass
    return (base, W, H, os.path.getsize(out)//1024)


if __name__ == '__main__':
    names = []
    for f in sorted(glob.glob(os.path.join(ASSETS, '*.svg'))):
        t = open(f, encoding='utf-8', errors='ignore').read(300)
        if 'VTracer' in t and 'viewBox' not in t:
            names.append(os.path.basename(f)[:-4])
    print('to rebuild:', len(names), flush=True)
    with ProcessPoolExecutor(max_workers=4) as ex:
        for i, res in enumerate(ex.map(job, names), 1):
            print('[%d/%d] %s %dx%d %dKB' % (i, len(names), res[0], res[1], res[2], res[3]), flush=True)