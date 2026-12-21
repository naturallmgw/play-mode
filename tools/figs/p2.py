from svg import Fig
f = Fig(900, 430)
f.text(20, 28, 'Turning left and right turns the body; looking up and down tilts only the head', size=15, weight=700, mono=False)
# hierarchy
f.text(20, 62, 'The player in the Hierarchy', size=13, weight=700, mono=False)
items = [(0, 'Player', 'CharacterController, FirstPersonController', 'p', 'yaw: turns around Y'),
         (1, 'CameraHolder', 'empty, at eye height (1.6 m)', 'g', 'pitch: tilts around X'),
         (2, 'Main Camera', 'Camera, Audio Listener', 'b', 'head bob moves it a little'),
         (1, 'Body', 'capsule mesh, no collider', 'dim', '')]
for i, (d, name, comp, col, note) in enumerate(items):
    y = 80 + i * 58
    x = 30 + d * 34
    if d: f.path(f'M {x - 20} {y - (80 if i == 3 else 18)} L {x - 20} {y + 20} L {x} {y + 20}', stroke='line')
    f.rect(x, y, 300 - d * 34, 40, fill=col, stroke=col, op=.14, r=8)
    f.text(x + 12, y + 17, name, size=13.5, weight=700)
    f.text(x + 12, y + 33, comp, size=11, fill='mute', mono=False)
    if note: f.text(350, y + 25, note, size=12, fill=col if col != 'dim' else 'mute', weight=700, mono=False)
f.text(30, 330, 'Splitting the two turns means the body never tilts, so walking', size=12.5, fill='mute', mono=False)
f.text(30, 348, 'stays flat even while you look at the sky.', size=12.5, fill='mute', mono=False)
# side view of pitch clamp
x0 = 560
f.line(x0 - 20, 50, x0 - 20, 410, stroke='line')
f.text(x0, 62, 'Pitch is clamped', size=13, weight=700, mono=False)
hx, hy = 640, 200
f.circle(hx, hy, 18, fill='p', stroke='p')
import math
for ang, lab, col in [(-62, 'look up: -85 at most', 'g'), (0, '0: level', 'ink'), (62, 'look down: +85 at most', 'g')]:
    a = math.radians(ang)
    f.arrow(hx, hy, hx + math.cos(a) * 110, hy + math.sin(a) * 110, stroke=col, sw=1.8, dash=None if ang == 0 else '6 4')
    f.text(hx + math.cos(a) * 118 + 6, hy + math.sin(a) * 118 + 4, lab, size=12, fill=col if col != 'ink' else 'mute', mono=False)
f.text(x0, 330, 'Past 90 degrees the view flips over.', size=12.5, fill='mute', mono=False)
f.text(x0, 350, 'Mathf.Clamp(pitch, -85, 85) stops it.', size=12.5, fill='mute', mono=False)
f.text(x0, 380, 'In Unity a positive X rotation', size=12.5, fill='mute', mono=False)
f.text(x0, 398, 'tilts the camera down.', size=12.5, fill='mute', mono=False)
f.save('p2-first-person')
