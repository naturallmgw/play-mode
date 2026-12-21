from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A combo is three timed attacks; a block is a cone in front', size=15, weight=700, mono=False)
# timeline
x0, y0, sc = 40, 70, 330  # px per second
attacks = [('Slash 1', .7, .18, .34, .32), ('Slash 2', .65, .16, .30, .30), ('Slash 3', 1.0, .30, .48, None)]
start = 0.0
starts = [0, .40, .78]  # chained at comboFrom + small press delay
for i, (name, dur, hs, he, cf) in enumerate(attacks):
    s = starts[i]; y = y0 + i * 46
    end = min(s + dur, starts[i + 1]) if i < 2 else s + dur
    f.rect(x0 + s * sc, y, (end - s) * sc, 30, fill='p', stroke='p', op=.12, r=5)
    f.rect(x0 + (s + hs) * sc, y, (he - hs) * sc, 30, fill='c', stroke='c', op=.35, r=3)
    f.text(x0 + s * sc + 6, y + 20, name, size=11.5, weight=700, mono=False)
    if cf is not None:
        f.line(x0 + (s + cf) * sc, y - 4, x0 + (s + cf) * sc, y + 34, stroke='w', sw=2)
# legend
ly = y0 + 3 * 46 + 6
f.rect(40, ly, 16, 12, fill='c', stroke='c', op=.35, r=2); f.text(62, ly + 11, 'hit window: the blade is swept for hits', size=11, fill='mute', mono=False)
f.line(330, ly - 1, 330, ly + 13, stroke='w', sw=2); f.text(338, ly + 11, 'combo opens: a press chains to the next', size=11, fill='mute', mono=False)
f.text(40, ly + 32, 'A press up to 0.3 s before the combo opens is remembered (the input buffer), so mashing still chains.', size=11, fill='mute', mono=False)
# time axis
f.line(x0, y0 + 3 * 46 - 8, x0 + 1.8 * sc * .62, y0 + 3 * 46 - 8, stroke='line')
# block cone (right)
cx, cy = 760, 215
f.text(650, 62, 'Block, seen from above', size=12.5, weight=700, mono=False)
import math
r = 110; a = 70
p1 = (cx + r * math.sin(math.radians(-a)), cy - r * math.cos(math.radians(-a)))
p2 = (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
d = f'M {cx} {cy} L {p1[0]:.1f} {p1[1]:.1f} A {r} {r} 0 0 1 {p2[0]:.1f} {p2[1]:.1f} Z'
f.add(f'<path d="{d}" fill="var(--w)" fill-opacity="0.15" stroke="var(--w)" stroke-width="1.5"/>')
f.circle(cx, cy, 14, fill='p', stroke='p')
f.arrow(cx, cy - 16, cx, cy - 50, stroke='ink')
f.text(cx + 8, cy - 40, 'facing', size=10.5, fill='mute', mono=False)
f.text(cx, cy - r - 8, 'blocked: 80% less, parry if just raised', size=10.5, anchor='middle', fill='w', mono=False)
f.text(cx, cy + 44, 'from the side or behind: full damage', size=10.5, anchor='middle', fill='c', mono=False)
f.line(20, 330, 880, 330)
f.text(20, 356, 'A hit at least as big as the threshold staggers: movement and attacks switch off for a moment.', size=12, fill='mute', mono=False)
f.text(20, 376, 'A parry (blocking just as the blow lands) staggers the attacker instead.', size=12, fill='mute', mono=False)
f.save('c7-melee')
