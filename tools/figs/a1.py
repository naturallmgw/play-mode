from svg import Fig
import math
f = Fig(900, 460)
f.text(20, 28, 'The guard is always in exactly one state, and its senses decide when to change', size=15, weight=700, mono=False)
f.text(20, 60, 'Can it see you? Three tests, cheapest first', size=13, weight=700, mono=False)
ex, ey = 60, 230
fov, rng = 70, 230
a0, a1 = math.radians(-fov / 2), math.radians(fov / 2)
p1 = (ex + rng * math.cos(a0), ey + rng * math.sin(a0)); p2 = (ex + rng * math.cos(a1), ey + rng * math.sin(a1))
f.path(f'M {ex} {ey} L {p1[0]:.1f} {p1[1]:.1f} A {rng} {rng} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} Z', stroke='a', fill='a', sw=1.5)
f.el[-1] = f.el[-1].replace('fill="var(--a)"', 'fill="var(--a)" fill-opacity=".1"')
f.circle(ex, ey, 13, fill='c', stroke='c'); f.text(ex - 22, ey + 34, 'guard', size=11.5, fill='c', mono=False)
f.rect(175, 175, 16, 50, fill='dim', stroke='line', op=.6, r=3); f.text(168, 168, 'wall', size=11, fill='mute', mono=False)
f.circle(270, 190, 10, fill='p', stroke='p'); f.text(250, 172, 'A: behind the wall', size=11.5, fill='mute', mono=False)
f.line(ex, ey, 176, 208, stroke='bad', sw=1.6, dash='5 4'); f.text(92, 205, 'blocked', size=11, fill='bad', mono=False)
f.circle(250, 270, 10, fill='p', stroke='p'); f.text(266, 275, 'B: seen', size=11.5, fill='ok', weight=700, mono=False)
f.line(ex, ey, 240, 268, stroke='ok', sw=1.8)
f.circle(120, 360, 10, fill='p', stroke='p'); f.text(136, 365, 'C: outside the cone', size=11.5, fill='mute', mono=False)
f.circle(360, 200, 10, fill='p', stroke='p'); f.text(330, 236, 'D: too far', size=11.5, fill='mute', mono=False)
f.lines(20, 420, ['1. distance  2. angle (Vector3.Angle)  3. a raycast to the player'], size=12, fill='mute', mono=False)
# state machine right
x0 = 500
f.line(x0 - 16, 50, x0 - 16, 440, stroke='line')
f.text(x0, 60, 'States and what moves between them', size=13, weight=700, mono=False)
S = {'Patrol': (520, 84, 'g'), 'Chase': (720, 84, 'a'), 'Attack': (720, 230, 'c'), 'Search': (520, 230, 'p'), 'Dead': (620, 360, 'dim')}
for n, (x, y, col) in S.items():
    f.box(x, y, 150, 44, n, col, size=13.5)
def t(x1, y1, x2, y2, lab, lx, ly):
    f.arrow(x1, y1, x2, y2, stroke='mute', sw=1.5); f.text(lx, ly, lab, size=11, fill='ink', mono=False)
t(672, 98, 718, 98, 'sees you', 664, 82)
t(795, 130, 795, 228, 'in range', 802, 184)
t(760, 228, 760, 132, 'too far', 708, 184)
t(718, 262, 672, 262, 'loses you', 664, 290)
t(560, 228, 560, 132, 'gives up', 498, 184)
t(640, 228, 724, 130, 'sees you', 650, 172)
f.text(560, 420, 'any state → Dead when health reaches 0', size=11.5, fill='mute', mono=False)
f.save('a1-enemy-ai')
