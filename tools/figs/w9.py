import math, random
from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Same seed, same world: rules plus repeatable randomness', size=15, weight=700, mono=False)
# panel 1: noise heightmap
f.text(20, 58, '1. Noise gives smooth heights', size=12.5, weight=700, mono=False)
n = 16; cs = 15; x0, y0 = 20, 70
def h(x, y):
    return 0.5 + 0.25*math.sin(x*0.45+1.3) * math.cos(y*0.38+0.4) + 0.2*math.sin((x+y)*0.21) + 0.08*math.cos(x*0.9-y*0.7)
for i in range(n):
    for j in range(n):
        v = max(0, min(1, h(i, j)))
        col = 'p' if v < 0.38 else ('w' if v < 0.7 else 'mute')
        f.rect(x0+i*cs, y0+j*cs, cs, cs, fill=col, stroke='none', op=0.25+0.6*v, r=0)
f.text(20, 330, 'water below 0.38, grass, then rock', size=10.5, fill='mute', mono=False)
# panel 2: dungeon
f.text(310, 58, '2. Rooms, then corridors between them', size=12.5, weight=700, mono=False)
rnd = random.Random(7)
gx, gy, g = 310, 70, 12
rooms = [(1,1,6,4),(10,2,5,5),(3,9,5,6),(12,11,6,5),(7,6,3,3)]
for (rx,ry,rw,rh) in rooms:
    f.rect(gx+rx*g, gy+ry*g, rw*g, rh*g, fill='a', stroke='a', op=.35, r=2)
centres = [(rx+rw//2, ry+rh//2) for rx,ry,rw,rh in rooms]
order = [0,4,1,3,2]
for a,b in zip(order, order[1:]):
    (ax,ay),(bx,by) = centres[a], centres[b]
    f.add(f'<path d="M{gx+ax*g+g/2} {gy+ay*g+g/2} L{gx+bx*g+g/2} {gy+ay*g+g/2} L{gx+bx*g+g/2} {gy+by*g+g/2}" stroke="var(--a)" stroke-width="{g*0.7}" stroke-opacity=".55" fill="none"/>')
f.text(310, 330, 'rooms that fit, joined in a chain', size=10.5, fill='mute', mono=False)
# panel 3: seed box
x3 = 620
f.text(x3, 58, '3. A seed makes it repeatable', size=12.5, weight=700, mono=False)
for i,(seed, note) in enumerate([('seed 42', 'level A'), ('seed 42', 'level A again'), ('seed 7', 'a different level')]):
    y = 80 + i*70
    f.rect(x3, y, 110, 46, fill='s', stroke='s', op=.15, r=8)
    f.text(x3+55, y+28, seed, size=12, anchor='middle', weight=700, fill='s', mono=True)
    f.arrow(x3+114, y+23, x3+150, y+23)
    f.text(x3+158, y+28, note, size=11.5, mono=False)
f.text(x3, 300, 'Share a seed and a friend plays', size=11, mono=False)
f.text(x3, 316, 'your exact level; a bug report', size=11, mono=False)
f.text(x3, 332, 'with a seed can be replayed.', size=11, mono=False)
f.save('w9-procgen')
