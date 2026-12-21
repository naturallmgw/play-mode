from svg import Fig
f = Fig(900, 365)
f.text(20, 28, 'One real Camera; many Cinemachine cameras take turns driving it', size=15, weight=700, mono=False)
cams = [('CM Follow', 'Priority 10', 'behind the player', 'p'), ('CM Orbit', 'Priority 5', 'mouse orbits around', 'g'), ('CM Cutscene', 'Priority 0 → 20', 'looks at the gate', 'a')]
for i, (n, p, d, col) in enumerate(cams):
    y = 56 + i * 76
    f.rect(20, y, 230, 62, fill=col, stroke=col, op=.12, r=8)
    f.text(32, y + 21, n, size=12.5, weight=700); f.text(238, y + 21, p, size=11, anchor='end', fill=col, weight=700)
    f.text(32, y + 42, d, size=11, fill='mute', mono=False)
    f.arrow(250, y + 31, 318, 150, stroke=col)
f.rect(322, 116, 190, 70, fill='panel', stroke='line', r=10)
f.text(334, 140, 'Main Camera', size=12.5, weight=700)
f.text(334, 158, '+ Cinemachine Brain', size=11.5, fill='mute')
f.text(334, 175, 'follows the winner', size=11, fill='mute', mono=False)
f.text(322, 214, 'Highest priority among', size=11.5, fill='mute', mono=False)
f.text(322, 230, 'active cameras wins;', size=11.5, fill='mute', mono=False)
f.text(322, 246, 'a change starts a blend.', size=11.5, fill='mute', mono=False)
# timeline
x0, y0, w = 560, 70, 320
f.text(x0, 56, 'Over time', size=12.5, weight=700, mono=False)
f.line(x0, y0 + 190, x0 + w, y0 + 190, stroke='mute'); f.text(x0 + w, y0 + 208, 'time →', size=10.5, anchor='end', fill='mute')
segs = [(0, 110, 'Follow', 'p'), (110, 150, 'blend', 'mute'), (150, 220, 'Cutscene', 'a'), (220, 260, 'blend', 'mute'), (260, 320, 'Follow', 'p')]
for a, b, n, col in segs:
    f.rect(x0 + a, y0 + 120, b - a, 36, fill=col if col != 'mute' else 'panel', stroke=col if col != 'mute' else 'line', op=.18 if col != 'mute' else 1, r=4)
    f.text(x0 + (a + b) / 2, y0 + 143, n, size=11, anchor='middle', fill='ink' if col != 'mute' else 'mute')
f.text(x0 + 110, y0 + 104, 'trigger: Cutscene', size=10.5, anchor='middle', fill='a')
f.text(x0 + 110, y0 + 90, '↓ priority 20', size=10.5, anchor='middle', fill='a')
f.text(x0 + 220, y0 + 104, 'back to 0', size=10.5, anchor='middle', fill='a')
f.line(x0 + 110, y0 + 108, x0 + 110, y0 + 118, stroke='a'); f.line(x0 + 220, y0 + 108, x0 + 220, y0 + 118, stroke='a')
f.text(x0, y0 + 20, 'Brain → Default Blend: Ease In Out, 1 s', size=11, fill='mute')
f.text(x0, y0 + 38, 'Each Cinemachine camera: Position Control', size=11, fill='mute')
f.text(x0, y0 + 54, '(Follow, Orbital Follow…) + Rotation Control', size=11, fill='mute')
f.text(x0, y0 + 70, '(Rotation Composer, Hard Look At…)', size=11, fill='mute')
f.line(20, 300, 880, 300)
f.text(20, 326, 'Code never moves the Main Camera. It changes which Cinemachine camera wins (Priority, or switching one on),', size=12, fill='mute', mono=False)
f.text(20, 344, 'what it follows (Follow and LookAt) and when to shake (an Impulse Source). Cinemachine does the smoothing.', size=12, fill='mute', mono=False)
f.save('b8-cinemachine')
