from svg import Fig
f = Fig(900, 340)
f.text(20, 28, 'A wave is data: groups of enemies, spaced out, then a break', size=15, weight=700, mono=False)
x0, sc = 40, 26
f.line(x0, 210, 880, 210, stroke='line')
for t in range(0, 33, 4):
    f.line(x0 + t * sc, 206, x0 + t * sc, 214, stroke='line'); f.text(x0 + t * sc, 230, f'{t}s', size=10, anchor='middle', fill='mute')
def wave(start, groups, end, label):
    f.rect(x0 + start * sc, 60, (end - start) * sc, 140, fill='a', stroke='a', op=.07, r=6)
    f.text(x0 + start * sc + 8, 78, label, size=12, weight=700, mono=False)
    for gi, (gs, n, iv, col, name) in enumerate(groups):
        y = 100 + gi * 38
        for k in range(n):
            f.circle(x0 + (start + gs + k * iv) * sc, y, 6, fill=col, stroke=col)
        f.text(x0 + (start + gs + n * iv) * sc + 4, y + 4, name, size=10.5, fill='mute', mono=False)
wave(0, [(0.5, 6, 1.0, 'p', '6 grunts, 1 s apart'), (4, 2, 2.0, 'c', '2 rifles')], 13, 'Wave 1')
f.rect(x0 + 13 * sc, 60, 5 * sc, 140, fill='w', stroke='w', op=.15, r=6)
f.text(x0 + 15.5 * sc, 135, 'break', size=11, anchor='middle', fill='w', mono=False)
f.text(x0 + 15.5 * sc, 151, '5 s', size=11, anchor='middle', fill='w', mono=False)
wave(18, [(0.5, 8, 0.7, 'p', '8 grunts'), (2, 4, 1.5, 'c', '4 rifles'), (6, 1, 1, 'g', 'brute')], 32, 'Wave 2')
f.text(20, 260, 'The wave ends when every enemy it spawned is dead, not when a timer runs out.', size=12, fill='mute', mono=False)
f.text(20, 290, 'Enemies come from a pool per prefab: dead ones are switched off and reused, health reset, warped to a spawn point.', size=12, fill='mute', mono=False)
f.text(20, 320, 'Spawn points the player can see, or that are too close, are skipped.', size=12, fill='mute', mono=False)
f.save('a5-waves')
