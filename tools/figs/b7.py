from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'Code asks for actions, not keys: bindings connect them to any device', size=15, weight=700, mono=False)
# devices
devs = [('Keyboard', 'W A S D, Space'), ('Gamepad', 'left stick, south button'), ('Mouse', 'left button'), ('Touch', 'on-screen stick')]
for i, (a, b) in enumerate(devs):
    y = 56 + i * 64
    f.rect(20, y, 190, 50, fill='panel', stroke='line', r=8)
    f.text(32, y + 21, a, size=12.5, weight=700); f.text(32, y + 38, b, size=11, fill='mute', mono=False)
# asset
f.rect(260, 50, 360, 270, fill='g', stroke='g', op=.08, r=12)
f.text(276, 74, 'InputSystem_Actions (asset)', size=12.5, weight=700)
f.text(276, 92, 'action map: Player', size=11.5, fill='mute')
acts = [('Move', 'Value · Vector2', 'WASD composite · left stick'), ('Jump', 'Button', 'Space · south button'), ('Attack', 'Button', 'left mouse · west button'), ('Look', 'Value · Vector2', 'mouse delta · right stick')]
for i, (n, t, b) in enumerate(acts):
    y = 104 + i * 52
    f.rect(276, y, 328, 44, fill='g', stroke='g', op=.14, r=8)
    f.text(288, y + 19, n, size=12.5, weight=700); f.text(380, y + 19, t, size=11, fill='mute')
    f.text(288, y + 35, b, size=11, fill='mute', mono=False)
for i in range(4):
    f.arrow(210, 81 + i * 64, 256, 81 + i * 64, stroke="mute")
# code
f.rect(670, 56, 210, 120, fill='p', stroke='p', op=.1, r=10)
f.text(682, 80, 'Polling', size=12.5, weight=700)
f.lines(682, 100, ['move.ReadValue<Vector2>()', 'jump.WasPressedThisFrame()', 'jump.IsPressed()'], size=11, gap=17)
f.text(682, 160, 'ask every frame', size=11, fill='mute', mono=False)
f.rect(670, 196, 210, 110, fill='a', stroke='a', op=.1, r=10)
f.text(682, 220, 'Events', size=12.5, weight=700)
f.lines(682, 240, ['jump.performed += OnJump;', 'jump.canceled += OnJumpEnd;'], size=11, gap=17)
f.text(682, 288, 'Unity calls you', size=11, fill='mute', mono=False)
f.arrow(620, 140, 666, 116, stroke='p'); f.arrow(620, 220, 666, 246, stroke='a')
f.text(20, 344, 'Change a binding in the asset (or let players rebind) and no code changes. One action works with every device at once,', size=12, fill='mute', mono=False)
f.text(20, 362, 'and the same script plays with keyboard and gamepad without an if for each.', size=12, fill='mute', mono=False)
f.save('b7-input')
