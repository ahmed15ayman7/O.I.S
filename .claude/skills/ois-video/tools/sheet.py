# usage: python3 sheet.py <project>  -> shots/sheet_N.png (4 scenes x 4 frames each)
import sys, os, glob
from PIL import Image, ImageDraw
D = sys.argv[1] + '/shots'; fs = sorted(f for f in glob.glob(D + '/*.png') if 'sheet' not in f)
w, h = 480, 270; per = 16
for k in range(0, len(fs), per):
    grp = fs[k:k + per]; im = Image.new('RGB', (w * 4, (h + 18) * ((len(grp) + 3) // 4)), 'black'); d = ImageDraw.Draw(im)
    for i, f in enumerate(grp):
        x, y = (i % 4) * w, (i // 4) * (h + 18); im.paste(Image.open(f).convert('RGB').resize((w, h)), (x, y + 18)); d.text((x + 4, y + 3), os.path.basename(f)[:-4], fill='white')
    im.save(f'{D}/sheet_{k // per}.png')
print('sheets', (len(fs) + per - 1) // per)
