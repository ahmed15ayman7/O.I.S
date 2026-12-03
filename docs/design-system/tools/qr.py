"""Real QR codes (byte mode, error correction H, versions 1-6) drawn in the O.I.S. style.

H keeps the code readable with the crest covering its centre. The style: navy modules with soft
corners, rounded finder rings with a gold centre, the crest on a white disc with navy and gold rings, on a
white card. Colours come from the qr-ink / qr-eye / qr-bg tokens, which keep the same value in
light and dark so the code always scans.
"""

# --- Reed-Solomon over GF(256), polynomial 0x11D ---
EXP = [0] * 512
LOG = [0] * 256
_x = 1
for _i in range(255):
    EXP[_i] = _x
    LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    EXP[_i] = EXP[_i - 255]


def _mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def _gen(n):
    g = [1]
    for i in range(n):
        ng = [0] * (len(g) + 1)
        for j, c in enumerate(g):
            ng[j] ^= c
            ng[j + 1] ^= _mul(c, EXP[i])
        g = ng
    return g


def _ec(data, n):
    g = _gen(n)
    rem = list(data) + [0] * n
    for i in range(len(data)):
        c = rem[i]
        if c:
            for j in range(1, len(g)):
                rem[i + j] ^= _mul(g[j], c)
    return rem[len(data):]


# version: (ec codewords per block, [data codewords of each block]) for level H
BLOCKS = {
    1: (17, [9]),
    2: (28, [16]),
    3: (22, [13, 13]),
    4: (16, [9, 9, 9, 9]),
    5: (22, [11, 11, 12, 12]),
    6: (28, [15, 15, 15, 15]),
}
ALIGN = {1: [], 2: [6, 18], 3: [6, 22], 4: [6, 26], 5: [6, 30], 6: [6, 34]}


def _codewords(data, ver):
    ecn, blocks = BLOCKS[ver]
    cap = sum(blocks)
    bits = [0, 1, 0, 0] + [int(b) for b in f'{len(data):08b}']
    for byte in data:
        bits += [int(b) for b in f'{byte:08b}']
    bits += [0] * min(4, cap * 8 - len(bits))
    bits += [0] * (-len(bits) % 8)
    words = [int(''.join(map(str, bits[i:i + 8])), 2) for i in range(0, len(bits), 8)]
    pad = [0xEC, 0x11]
    while len(words) < cap:
        words.append(pad[(len(words) - len(bits) // 8) % 2])
    out_blocks, ec_blocks, k = [], [], 0
    for n in blocks:
        out_blocks.append(words[k:k + n])
        ec_blocks.append(_ec(words[k:k + n], ecn))
        k += n
    res = []
    for i in range(max(blocks)):
        for b in out_blocks:
            if i < len(b):
                res.append(b[i])
    for i in range(ecn):
        for b in ec_blocks:
            res.append(b[i])
    return res


def _base(ver):
    n = 17 + 4 * ver
    m = [[None] * n for _ in range(n)]

    def finder(r, c):
        for dr in range(-1, 8):
            for dc in range(-1, 8):
                rr, cc = r + dr, c + dc
                if 0 <= rr < n and 0 <= cc < n:
                    on = 0 <= dr <= 6 and 0 <= dc <= 6 and (dr in (0, 6) or dc in (0, 6) or (2 <= dr <= 4 and 2 <= dc <= 4))
                    m[rr][cc] = 1 if on else 0
    finder(0, 0); finder(0, n - 7); finder(n - 7, 0)
    for i in range(8, n - 8):
        m[6][i] = m[i][6] = 1 if i % 2 == 0 else 0
    pos = ALIGN[ver]
    for r in pos:
        for c in pos:
            if m[r][c] is not None:
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    m[r + dr][c + dc] = 1 if max(abs(dr), abs(dc)) != 1 else 0
    m[n - 8][8] = 1  # dark module
    for i in range(9):  # reserve format areas
        if m[8][i] is None: m[8][i] = 0
        if m[i][8] is None: m[i][8] = 0
    for i in range(8):
        if m[8][n - 1 - i] is None: m[8][n - 1 - i] = 0
        if m[n - 1 - i][8] is None: m[n - 1 - i][8] = 0
    return m


MASKS = [
    lambda r, c: (r + c) % 2 == 0, lambda r, c: r % 2 == 0, lambda r, c: c % 3 == 0,
    lambda r, c: (r + c) % 3 == 0, lambda r, c: (r // 2 + c // 3) % 2 == 0,
    lambda r, c: (r * c) % 2 + (r * c) % 3 == 0, lambda r, c: ((r * c) % 2 + (r * c) % 3) % 2 == 0,
    lambda r, c: ((r + c) % 2 + (r * c) % 3) % 2 == 0,
]


def _format_bits(mask):
    d = (0b10 << 3) | mask  # level H = 10
    v = d << 10
    for i in range(14, 9, -1):
        if v & (1 << i):
            v ^= 0x537 << (i - 10)
    return ((d << 10) | v) ^ 0x5412


def _place(base, words, mask):
    n = len(base)
    m = [row[:] for row in base]
    fn = [[base[r][c] is not None for c in range(n)] for r in range(n)]
    bits = []
    for w in words:
        bits += [(w >> (7 - i)) & 1 for i in range(8)]
    k, up, c = 0, True, n - 1
    while c > 0:
        if c == 6:
            c -= 1
        for i in range(n):
            r = n - 1 - i if up else i
            for cc in (c, c - 1):
                if not fn[r][cc]:
                    b = bits[k] if k < len(bits) else 0
                    k += 1
                    m[r][cc] = b ^ (1 if MASKS[mask](r, cc) else 0)
        up = not up
        c -= 2
    f = _format_bits(mask)
    fb = [(f >> i) & 1 for i in range(15)]
    for i in range(6):
        m[i][8] = fb[i]
    m[7][8] = fb[6]
    m[8][8] = fb[7]
    m[8][7] = fb[8]
    for i in range(9, 15):
        m[8][14 - i] = fb[i]
    for i in range(8):
        m[8][n - 1 - i] = fb[i]
    for i in range(8, 15):
        m[n - 15 + i][8] = fb[i]
    m[n - 8][8] = 1
    return m


def _penalty(m):
    n = len(m)
    p = 0
    for rows in (m, [list(x) for x in zip(*m)]):
        for row in rows:
            run = 1
            for i in range(1, n):
                if row[i] == row[i - 1]:
                    run += 1
                else:
                    if run >= 5: p += run - 2
                    run = 1
            if run >= 5: p += run - 2
            s = ''.join(map(str, row))
            p += 40 * (s.count('10111010000') + s.count('00001011101'))
    for r in range(n - 1):
        for c in range(n - 1):
            if m[r][c] == m[r + 1][c] == m[r][c + 1] == m[r + 1][c + 1]:
                p += 3
    dark = sum(map(sum, m))
    p += 10 * (abs(dark * 20 - n * n * 10) // (n * n))
    return p


def matrix(text):
    data = text.encode('utf-8')
    for ver in range(1, 7):
        if len(data) + 2 <= sum(BLOCKS[ver][1]):
            break
    else:
        raise ValueError('text too long for a version 6 QR at level H')
    base = _base(ver)
    words = _codewords(data, ver)
    best = min((_penalty(_place(base, words, k)), k) for k in range(8))
    return _place(base, words, best[1])


CREST = '../../assets/Logos/ois-crest.png'
_uid = [0]


def svg(text, size=160, crest=CREST, label='رمز QR للتحقق', cls='qrc', card=True):
    """The branded QR as inline SVG. card=False drops the white card padding (for tight spots)."""
    m = matrix(text)
    n = len(m)
    q = 2 if card else 1  # quiet zone in modules (the card adds the rest)
    _uid[0] += 1
    cid = f'qrc{_uid[0]}'
    hole = n * 0.34  # crest disc diameter in modules (~13% of the area; level H recovers 30%)
    c0 = n / 2
    eyes = [(0, 0), (0, n - 7), (n - 7, 0)]

    def in_eye(r, c):
        return any(er <= r < er + 7 and ec <= c < ec + 7 for er, ec in eyes)

    def in_hole(r, c):
        return (r + .5 - c0) ** 2 + (c + .5 - c0) ** 2 <= (hole / 2 + .7) ** 2

    mods = []
    for r in range(n):
        for c in range(n):
            if m[r][c] and not in_eye(r, c) and not in_hole(r, c):
                mods.append(f'<rect x="{c+.05:.2f}" y="{r+.05:.2f}" width=".9" height=".9" rx=".22"/>')
    path = ''.join(mods)
    eye = ''.join(
        f'<rect x="{ec+.5}" y="{er+.5}" width="6" height="6" rx="1.9" fill="none" stroke="var(--qr-ink)" stroke-width="1"/>'
        f'<rect x="{ec+2}" y="{er+2}" width="3" height="3" rx=".9" fill="var(--qr-eye)"/>'
        for er, ec in eyes)
    rr = hole / 2
    logo = (f'<circle cx="{c0}" cy="{c0}" r="{rr:.2f}" fill="var(--qr-bg)" stroke="var(--qr-ink)" stroke-width=".5"/>'
            f'<circle cx="{c0}" cy="{c0}" r="{rr-.65:.2f}" fill="none" stroke="var(--qr-eye)" stroke-width=".35"/>'
            f'<clipPath id="{cid}"><circle cx="{c0}" cy="{c0}" r="{rr-.85:.2f}"/></clipPath>'
            f'<image href="{crest}" x="{c0-rr+1.05:.2f}" y="{c0-rr+1.05:.2f}" width="{2*rr-2.1:.2f}" height="{2*rr-2.1:.2f}" '
            f'preserveAspectRatio="xMidYMid meet" clip-path="url(#{cid})"/>')
    vb = n + 2 * q
    bg = (f'<rect x="{-q}" y="{-q}" width="{vb}" height="{vb}" rx="{vb*.09:.2f}" fill="var(--qr-bg)"/>' if card else
          f'<rect x="{-q}" y="{-q}" width="{vb}" height="{vb}" fill="var(--qr-bg)"/>')
    return (f'<svg class="{cls}" viewBox="{-q} {-q} {vb} {vb}" width="{size}" height="{size}" role="img" aria-label="{label}">'
            f'{bg}<g fill="var(--qr-ink)">{path}</g>{eye}{logo}</svg>')


def code(seed):
    """A short verification code like K7Q2-9XMA, stable per seed."""
    a = 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'
    x = (seed * 2654435761 + 12345) & 0xFFFFFFFF
    out = ''
    for i in range(8):
        out += a[x % len(a)]
        x = (x * 1103515245 + 12345) & 0xFFFFFFFF
    return out[:4] + '-' + out[4:]
