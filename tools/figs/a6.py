from svg import Fig
f = Fig(900, 370)
f.text(20, 28, 'A boss is a few readable attacks, phases, and a place to aim', size=15, weight=700, mono=False)
# health bar with phase marker
f.text(20, 62, 'Health and phases', size=12.5, weight=700, mono=False)
f.rect(20, 74, 520, 24, stroke='line', r=4)
f.rect(20, 74, 260, 24, fill='c', stroke='none', op=.18, r=4)
f.rect(280, 74, 260, 24, fill='a', stroke='none', op=.22, r=0)
f.line(280, 68, 280, 104, stroke='bad', sw=2)
f.text(410, 91, 'Phase 1: slam, volley', size=11, anchor='middle', mono=False)
f.text(150, 91, 'Phase 2: + charge, faster', size=11, anchor='middle', mono=False)
f.text(280, 120, '50%: roar, invulnerable for 2 s, music and camera change', size=10.5, anchor='middle', fill='bad', mono=False)
# telegraph timeline
f.text(20, 158, 'Every attack: warn, strike, recover', size=12.5, weight=700, mono=False)
segs = [('wind-up: ring grows', 1.2, 'a'), ('strike', 0.2, 'bad'), ('recover: your chance', 1.4, 'w')]
x = 20
for name, d, col in segs:
    w = d * 170
    f.rect(x, 170, w, 34, fill=col, stroke=col, op=.2, r=4)
    f.text(x + w / 2, 192, name, size=11, anchor='middle', mono=False)
    x += w + 4
f.text(20, 228, 'The wind-up is long enough to react; the recovery is when the weak point is easiest to hit.', size=11, fill='mute', mono=False)
# boss body with zones
bx, by = 720, 210
f.rect(bx - 70, by - 110, 140, 180, fill='c', stroke='c', op=.12, r=30)
f.text(bx, by + 40, 'armour \u00d70.25', size=11, anchor='middle', fill='c', mono=False)
f.circle(bx, by - 60, 20, fill='y', stroke='y')
f.text(bx, by - 22, 'weak point \u00d73', size=11, anchor='middle', fill='mute', mono=False)
f.text(bx, by - 128, 'Boss', size=13, anchor='middle', weight=700, mono=False)
f.text(640, 320, 'Each collider forwards damage to one Health,', size=11, fill='mute', mono=False)
f.text(640, 336, 'multiplied: aiming matters.', size=11, fill='mute', mono=False)
f.line(20, 260, 590, 260)
f.text(20, 286, 'Attacks are coroutines picked at random (never the same twice in a row),', size=12, fill='mute', mono=False)
f.text(20, 306, 'with a pause between them. Phase 2 adds an attack and shortens the pauses.', size=12, fill='mute', mono=False)
f.text(20, 336, 'An arena trigger starts the fight: gates close, the boss camera takes over,', size=12, fill='mute', mono=False)
f.text(20, 356, 'the health bar appears and the music changes.', size=12, fill='mute', mono=False)
f.save('a6-boss')
