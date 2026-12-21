from svg import Fig
import math
f = Fig(900, 430)
f.text(20, 28, 'Pushing "forward" means "away from the camera", not "along +Z"', size=15, weight=700, mono=False)
# left panel: top-down view
f.text(20, 58, 'Seen from above', size=13, weight=700, mono=False)
cx, cy = 210, 230
for i in range(-4, 5):
    f.line(cx - 160, cy + i * 40, cx + 160, cy + i * 40, stroke='line', sw=.6)
    f.line(cx + i * 40, cy - 160, cx + i * 40, cy + 160, stroke='line', sw=.6)
f.arrow(cx - 150, cy + 150, cx - 110, cy + 150, stroke='x', sw=2); f.text(cx - 104, cy + 154, 'X', size=12, fill='x', weight=700)
f.arrow(cx - 150, cy + 150, cx - 150, cy + 110, stroke='z', sw=2); f.text(cx - 154, cy + 104, 'Z', size=12, fill='z', weight=700)
# camera behind-left, yaw 40 degrees
yaw = math.radians(40)
camx, camy = cx - 95, cy + 105
f.rect(camx - 14, camy - 10, 28, 20, fill='g', stroke='g', op=.3, r=4)
f.text(camx - 18, camy + 30, 'camera', size=11.5, fill='g', mono=False)
fx, fy = math.sin(yaw), -math.cos(yaw)
f.line(camx, camy, cx - fx * 18, cy - fy * 18, stroke='g', sw=1.5, dash='5 4')
# player
f.circle(cx, cy, 14, fill='p', stroke='p')
# input forward -> camera forward direction
f.arrow(cx, cy, cx + fx * 80, cy + fy * 80, stroke='ok', sw=2.2)
f.text(cx + fx * 86 + 4, cy + fy * 86, 'stick up', size=12, fill='ok', weight=700, mono=False)
# input right -> camera right
rx, ry = math.cos(yaw), math.sin(yaw)
f.arrow(cx, cy, cx + rx * 60, cy + ry * 60, stroke='a', sw=2.2)
f.text(cx + rx * 66, cy + ry * 66 + 12, 'stick right', size=12, fill='a', weight=700, mono=False)
f.text(20, 410, 'The input turns with the camera.', size=12.5, fill='mute', mono=False)
# right panel: the maths
x0 = 440
f.line(x0 - 20, 50, x0 - 20, 395, stroke='line')
f.text(x0, 58, 'Each frame, in ThirdPersonController', size=13, weight=700, mono=False)
rows = [
 ('1', 'read the stick', 'input = (x, y)', 'p'),
 ('2', 'angle of the stick', 'atan2(x, y)', 'p'),
 ('3', '+ camera yaw', 'target = stick angle + camera.y', 'g'),
 ('4', 'turn smoothly', 'SmoothDampAngle(current, target)', 'a'),
 ('5', 'move that way', 'Euler(0, target, 0) * forward', 'ok'),
 ('6', 'add gravity', 'vy += gravity * dt', 'c'),
 ('7', 'one Move call', 'controller.Move(velocity * dt)', 'b'),
]
for i, (n, a, b, col) in enumerate(rows):
    y = 80 + i * 44
    f.rect(x0, y, 30, 30, fill=col, stroke=col, op=.25, r=6)
    f.text(x0 + 15, y + 20, n, size=13, anchor='middle', weight=700)
    f.text(x0 + 44, y + 13, a, size=12.5, weight=700, mono=False)
    f.text(x0 + 44, y + 28, b, size=12, fill='mute')
f.text(x0, 410, 'Jump speed for a height h: v = sqrt(2gh).', size=12.5, fill='mute', mono=False)
f.save('p1-camera-relative')
