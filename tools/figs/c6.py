from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'One hit, three answers: what was hit decides the effect', size=15, weight=700, mono=False)
# left: hit -> surface lookup
f.box(20, 60, 150, 46, 'Gun hits', col='c', size=13)
f.text(95, 124, 'HitSomething(hit)', size=11, anchor='middle', fill='mute')
f.arrow(170, 83, 218, 83)
f.box(220, 60, 170, 46, 'Surface on collider?', col='p', size=12)
f.text(305, 124, 'no Surface: use default', size=11, anchor='middle', fill='mute', mono=False)
f.arrow(390, 83, 438, 83)
# table of surface types
x0, y0 = 440, 50
cols = [('SurfaceType', 110), ('impact', 110), ('decal', 100), ('sound', 120)]
x = x0
for name, w in cols:
    f.text(x + 6, y0 + 16, name, size=11.5, weight=700, mono=False); x += w
rows = [('Wood', 'splinters', 'dark hole', 'thock'), ('Metal', 'sparks', 'bright dent', 'ping'),
        ('Concrete', 'dust puff', 'chipped hole', 'crack'), ('Flesh', 'red mist', 'none', 'thud')]
for i, r in enumerate(rows):
    y = y0 + 26 + i * 34
    f.rect(x0, y, 440, 30, fill='w' if i % 2 == 0 else 'none', stroke='line', op=.08, r=4)
    x = x0
    for (name, w), v in zip(cols, r):
        f.text(x + 6, y + 20, v, size=11.5, weight=700 if name == 'SurfaceType' else 400, mono=False, fill='ink' if name == 'SurfaceType' else 'mute'); x += w
# pool lifecycle
f.text(20, 218, 'Effects come from a pool, not Instantiate', size=12.5, weight=700, mono=False)
steps = [('Spawn', 'take an idle copy, or make one'), ('Play', 'particles, sound, light'), ('Finished', 'lifetime ends or particles stop'), ('Release', 'switch off, back in the pool')]
for i, (t, s) in enumerate(steps):
    bx = 20 + i * 215
    f.box(bx, 232, 185, 58, t, col='w', size=13, sub=s)
    if i < 3: f.arrow(bx + 186, 261, bx + 213, 261)
f.path('M 765 292 C 765 336, 110 336, 110 292', stroke='mute', dash='4 4', arrow=True)
f.text(437, 310, 'the same few copies are reused all game', size=11, anchor='middle', fill='mute', mono=False)
f.line(20, 346, 880, 346)
f.text(20, 372, 'Decals have a cap: past it, the oldest hole is reused, so a long fight never piles up thousands of objects.', size=12, fill='mute', mono=False)
f.save('c6-hits')
