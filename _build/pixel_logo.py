"""Pixel-art pieces of the Pickle sa Balay logo: the puppy with a paddle, the house roof and the ball.

Each piece is drawn on a small grid (one letter per pixel) and turned into an SVG of merged rects.
Run this file directly to write preview PNGs to the scratch folder given as the first argument.
"""

PALETTE = {
    'o': '#5E4766',  # outline
    'c': '#FEE5AE',  # coat
    's': '#F6C77F',  # coat shade / ears
    'k': '#3B2A47',  # eyes, nose
    'w': '#FFFFFF',  # eye shine
    't': '#F9A39A',  # tongue
    'b': '#F7C1C8',  # cheek blush
    'l': '#C9B5DC',  # lavender (bandana, paddle)
    'L': '#A88FC2',  # lavender shade
    'h': '#BFEDE3',  # mint heart
    'r': '#A88FC2',  # roof
    'y': '#EBD7B4',  # ball
    'Y': '#D4B989',  # ball shade
    'z': '#FFF7E8',  # ball holes
}


class Grid:
    def __init__(self, w, h):
        self.w, self.h = w, h
        self.px = [[None] * w for _ in range(h)]

    def put(self, x, y, s):
        """Write a row of pixels starting at (x, y); '.' leaves a pixel as it is, ' ' clears it."""
        for i, ch in enumerate(s):
            if ch == '.':
                continue
            if 0 <= x + i < self.w and 0 <= y < self.h:
                self.px[y][x + i] = None if ch == ' ' else ch

    def rows(self, x, y, lines):
        for j, line in enumerate(lines):
            self.put(x, y + j, line)

    def svg(self, cls=''):
        out = []
        for y in range(self.h):
            x = 0
            while x < self.w:
                ch = self.px[y][x]
                if ch is None:
                    x += 1; continue
                x2 = x
                while x2 + 1 < self.w and self.px[y][x2 + 1] == ch:
                    x2 += 1
                out.append(f'<rect x="{x}" y="{y}" width="{x2 - x + 1}" height="1" fill="{PALETTE[ch]}"/>')
                x = x2 + 1
        c = f' class="{cls}"' if cls else ''
        return (f'<svg{c} viewBox="0 0 {self.w} {self.h}" shape-rendering="crispEdges" aria-hidden="true">'
                + ''.join(out) + '</svg>')

    def png(self, path, scale=12):
        from PIL import Image
        im = Image.new('RGBA', (self.w * scale, self.h * scale), (247, 244, 250, 255))
        for y in range(self.h):
            for x in range(self.w):
                ch = self.px[y][x]
                if ch:
                    col = PALETTE[ch]
                    rgb = tuple(int(col[i:i + 2], 16) for i in (1, 3, 5))
                    for yy in range(y * scale, (y + 1) * scale):
                        for xx in range(x * scale, (x + 1) * scale):
                            im.putpixel((xx, yy), rgb + (255,))
        im.save(path)


def dog():
    """Golden puppy in a lavender bandana, waving a paddle with a mint heart."""
    g = Grid(38, 38)
    # paddle (behind the paw)
    g.rows(26, 0, [
        '.ooooooo.',
        'olllllllo',
        'ollhlhllo',
        'olhhhhhlo',
        'olhhhhhlo',
        'ollhhhllo',
        'olllhlllo',
        'olllllllo',
        'olllllllo',
        'oLllllllo',
        '.oLllllo.',
        '..ooooo..',
        '...oLo...',
        '...oLo...',
        '...oLo...',
    ])
    # tail with wag marks
    g.rows(0, 14, [
        '.L',
        'L',
        '.L..oo',
        '...osso',
        '...osso',
        '....osso',
        '.....osso',
        '......osso',
    ])
    # body
    g.rows(6, 20, [
        '.oooooooooooooo',
        'occcccccccccccco',
        'occcccccccccccccco',
        'osccccccccccccccco',
        'osccccccccccccccco',
        'osccccccccccccccco',
        'osccccccccccccccco',
        'osccccccccccccccco',
        'oscccccccccccccco',
        'oscccccccccccccco',
        '.osccccccccccccco',
        '.oscco.....osccco',
        '.oscco.....oscco',
        '.oscco.....oscco',
        '.oooooo....oooooo',
    ])
    # raised arm up to the paw on the handle
    g.rows(21, 16, [
        '......occco',
        '.....occco',
        '....occco',
        '...occco',
        '..occco',
        '.occco',
        'occco',
    ])
    g.rows(27, 11, ['.oooo.', 'occcco', 'occcco', 'occcco', 'occcco', '.oooo'])
    # head
    g.rows(4, 3, [
        '.....oooooooooo',
        '...ooccccccccccoo',
        '..occccccccccccccco',
        '.occcccccccccccccccco',
        '.occcccccccccccccccco',
        'occcccccccccccccccccco',
        'occcccccccccccccccccco',
        'occcccccccccccccccccco',
        'occcccccccccccccccccco',
        'occcccccccccccccccccco',
        'occcccccccccccccccccco',
        'occcccccccccccccccccco',
        '.occcccccccccccccccco',
        '.occcccccccccccccccco',
        '..occcccccccccccccco',
        '...ooccccccccccccoo',
        '.....oooooooooooo',
    ])
    # floppy ears
    g.rows(1, 5, [
        '...ooooo',
        '..osssso',
        '.ossssso',
        'osssssso',
        'osssssso',
        'osssssso',
        'ossssso',
        '.osssso',
        '..oooo',
    ])
    g.rows(19, 5, [
        'ooooo',
        'ossssoo',
        'osssssso',
        'osssssso',
        'osssssso',
        'osssssso',
        '.ossssso',
        '.osssso',
        '..oooo',
    ])
    # face
    for ex in (10, 17):
        g.put(ex, 8, 'kw'); g.put(ex, 9, 'kk'); g.put(ex, 10, 'kk')
    g.put(7, 12, 'bb'); g.put(20, 12, 'bb')
    g.put(13, 11, 'kkkk'); g.put(14, 12, 'kk')
    g.put(11, 13, 'o......o')
    g.put(12, 14, 'oookkooo')
    g.put(14, 15, 'otto')
    g.put(15, 16, 'oo')
    # bandana with a mint heart
    g.rows(5, 19, [
        'ooooooooooooooooo',
        '.oLlllllllllllllo',
        '..olllhlhlllllo',
        '...olllhhhllllo',
        '....olllhllllo',
        '.....ollllllo',
        '......ollllo',
        '.......ollo',
        '........oo',
    ])
    return g


def roof(w=72):
    """Pixel roof line with a four-pane window and a chimney, peak in the middle."""
    h = w // 2 // 2 + 6
    g = Grid(w, h)
    peak = w // 2
    for i in range(peak + 1):
        y = 2 + i // 2
        if y + 2 >= h:
            break
        for dx in (-i, i - 1):
            x = peak + dx
            for t in range(3):
                g.put(x, y + t, 'r')
    # chimney on the right slope
    cx = peak + w // 4
    for y in range(1, 2 + (cx - peak) // 2 + 1):
        g.put(cx, y, 'rrrr')
    # window under the peak
    g.rows(peak - 4, 9, ['rrrr.rrrr', 'rrrr.rrrr', 'rrrr.rrrr', '', 'rrrr.rrrr', 'rrrr.rrrr', 'rrrr.rrrr'])
    return g


def ball():
    g = Grid(13, 13)
    g.rows(0, 0, [
        '....ooooo....',
        '..ooyyyyyoo..',
        '.oyyzyyyzyyo.',
        '.oyyyyyyyyyo.',
        'oyzyyyzyyyzyo',
        'oyyyyyyyyyyyo',
        'oyyyzyyyzyyyo',
        'oyyyyyyyyyyYo',
        'oyzyyyzyyyzYo',
        '.oyyyyyyyyYo.',
        '.oYyyzyyyYYo.',
        '..ooYYYYYoo..',
        '....ooooo....',
    ])
    return g


if __name__ == '__main__':
    import os, sys
    out = sys.argv[1]
    dog().png(os.path.join(out, 'dog.png'))
    roof().png(os.path.join(out, 'roof.png'), 8)
    ball().png(os.path.join(out, 'ball.png'))
