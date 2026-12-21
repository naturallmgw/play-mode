from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A 2D platformer: tiles on a grid, a sprite with a Rigidbody2D', size=15, weight=700, mono=False)
s = 30; ox, oy = 20, 60
# tile grid 14 x 9
for gx in range(15):
    f.line(ox+gx*s, oy, ox+gx*s, oy+9*s, stroke='line', sw=.6)
for gy in range(10):
    f.line(ox, oy+gy*s, ox+14*s, oy+gy*s, stroke='line', sw=.6)
ground = [(x,8) for x in range(0,6)] + [(x,8) for x in range(9,14)] + [(x,7) for x in range(11,14)] + [(6,5),(7,5),(8,5)]
for x,y in ground:
    f.rect(ox+x*s, oy+y*s, s, s, fill='w', stroke='w', op=.45, r=0)
for x in range(6,9):
    f.rect(ox+x*s, oy+8*s+18, s, 12, fill='bad', stroke='bad', op=.6, r=0)
f.text(ox+7.5*s, oy+9*s+22, 'spikes (hazard tilemap)', size=10.5, anchor='middle', fill='bad', mono=False)
# player
px, py = ox+3*s+3, oy+6*s+2
f.rect(px, py, 24, 56, fill='p', stroke='p', op=.5, r=8)
f.rect(px-2, py+56, 28, 6, fill='none', stroke='a', op=1, r=1)
f.line(px+26, py+59, px+60, py+30, stroke='a')
f.text(px+63, py+30, 'ground check box', size=10.5, fill='a', mono=False)
# jump arc
f.add(f'<path d="M{px+12} {py} Q {ox+7*s} {oy-10} {ox+11.5*s} {oy+7*s-4}" stroke="var(--p)" stroke-width="2" stroke-dasharray="5 4" fill="none"/>')
f.text(ox+9*s, oy+1.3*s, 'jump arc: lighter going up,', size=10.5, fill='p', mono=False)
f.text(ox+9*s, oy+1.3*s+15, 'heavier falling', size=10.5, fill='p', mono=False)
# right panel: timing aids
x0 = 470
f.text(x0, 70, 'Small timing aids that make it feel fair', size=13, weight=700, mono=False)
rows = [('Coyote time', 'jump still works 0.1 s after walking off a ledge', 'w'),
        ('Jump buffer', 'a press 0.1 s before landing still jumps', 'p'),
        ('Variable height', 'letting go early cuts the jump short', 'a'),
        ('Fall gravity', 'gravity \u00d7 2 on the way down: snappier', 'c'),
        ('One-way platforms', 'jump up through, stand on top, drop down', 's')]
for i,(t,d,c) in enumerate(rows):
    y = 90 + i*52
    f.rect(x0, y, 410, 42, fill=c, stroke=c, op=.13, r=8)
    f.text(x0+12, y+18, t, size=12, weight=700, fill=c, mono=False)
    f.text(x0+12, y+34, d, size=11, fill='mute', mono=False)
f.text(20, 388, 'Physics is the same idea as 3D, with Rigidbody2D and Collider2D: the two worlds never touch each other.', size=12, fill='mute', mono=False)
f.save('w7-platformer')
