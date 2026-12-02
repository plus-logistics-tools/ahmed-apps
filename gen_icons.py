import zlib, struct, os, math
def png(path, n, c1, c2, shape):
    rows = []
    for y in range(n):
        row = bytearray([0])
        for x in range(n):
            t = y / n
            r = int(c1[0] + (c2[0]-c1[0])*t); g = int(c1[1] + (c2[1]-c1[1])*t); b = int(c1[2] + (c2[2]-c1[2])*t)
            if shape(x/n, y/n):
                r, g, b = 255, 255, 255
            row += bytes((r, g, b))
        rows.append(bytes(row))
    raw = b''.join(rows)
    def chunk(t, d):
        c = struct.pack('>I', len(d)) + t + d
        return c + struct.pack('>I', zlib.crc32(t + d) & 0xffffffff)
    data = b'\x89PNG\r\n\x1a\n' + chunk(b'IHDR', struct.pack('>IIBBBBB', n, n, 8, 2, 0, 0, 0)) + chunk(b'IDAT', zlib.compress(raw, 9)) + chunk(b'IEND', b'')
    open(path, 'wb').write(data)
def seg(px, py, ax, ay, bx, by, w):
    dx, dy = bx-ax, by-ay
    t = max(0, min(1, ((px-ax)*dx + (py-ay)*dy) / (dx*dx + dy*dy)))
    return math.hypot(px-(ax+t*dx), py-(ay+t*dy)) < w
def check(x, y): return seg(x, y, .27, .52, .43, .68, .045) or seg(x, y, .43, .68, .74, .34, .045)
def coin(x, y):
    d = math.hypot(x-.5, y-.5)
    return (.26 < d < .33) or seg(x, y, .5, .36, .5, .64, .035) or seg(x, y, .42, .43, .58, .43, .03) or seg(x, y, .42, .57, .58, .57, .03)
def bowl(x, y):
    d = math.hypot(x-.5, y-.45)
    inb = d < .27 and y > .45
    steam = any(seg(x, y, sx, .32, sx, .22, .022) for sx in (.4, .5, .6))
    return inb or steam or (.38 < x < .62 and .72 < y < .76)
apps = {'work': ((22, 120, 110), (14, 70, 90), check), 'money': ((220, 120, 40), (150, 60, 30), coin), 'menu': ((200, 50, 60), (120, 25, 50), bowl)}
base = os.path.dirname(os.path.abspath(__file__))
for name, (c1, c2, shape) in apps.items():
    for n, f in ((180, 'icon-180.png'), (192, 'icon-192.png'), (512, 'icon-512.png')):
        png(os.path.join(base, name, f), n, c1, c2, shape)
