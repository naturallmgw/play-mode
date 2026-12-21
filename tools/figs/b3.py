from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'Unity calls your methods; you never call Update yourself', size=15, weight=700, mono=False)
# start-up column
f.text(20, 62, 'Once, when the object appears', size=12, fill='mute', weight=700, mono=False)
for i, (n, d) in enumerate([('Awake', 'set up yourself'), ('OnEnable', 'subscribe to events'), ('Start', 'talk to other objects')]):
    y = 74 + i * 56
    f.rect(20, y, 190, 44, fill='b', stroke='b', op=.13, r=8)
    f.text(32, y + 19, n + '()', size=13, weight=700)
    f.text(32, y + 35, d, size=11, fill='mute', mono=False)
    if i < 2: f.arrow(115, y + 44, 115, y + 54)
f.arrow(210, 214, 262, 214, stroke='b')
# frame loop
x0, y0 = 270, 54
f.rect(x0, y0, 400, 300, fill='none', stroke='line', r=14, dash='5 4')
f.text(x0 + 16, y0 + 24, 'Every frame, about 60 times a second', size=12, fill='mute', weight=700, mono=False)
steps = [('FixedUpdate()', 'physics step: 0, 1 or more times', 'w'), ('physics runs', 'collisions → OnCollision… / OnTrigger…', 'mute'),
         ('Update()', 'input, movement, game logic', 'p'), ('LateUpdate()', 'after all Updates: cameras', 'p'), ('render', 'the frame is drawn', 'mute')]
for i, (n, d, col) in enumerate(steps):
    y = y0 + 40 + i * 50
    f.rect(x0 + 20, y, 360, 40, fill=col if col != 'mute' else 'panel', stroke=col if col != 'mute' else 'line', op=.13 if col != 'mute' else 1, r=8)
    f.text(x0 + 34, y + 17, n, size=13, weight=700 if col != 'mute' else 400)
    f.text(x0 + 34, y + 32, d, size=11, fill='mute', mono=False)
    if i < 4: f.arrow(x0 + 200, y + 40, x0 + 200, y + 48)
f.path(f'M {x0+380} {y0+270} C {x0+430} {y0+270}, {x0+430} {y0+60}, {x0+382} {y0+60}', stroke='p', arrow=True)
f.text(x0 + 390, y0 + 170, 'next', size=11, fill='p')
f.text(x0 + 390, y0 + 184, 'frame', size=11, fill='p')
# end column
x1 = 720
f.arrow(x0 + 400, 300, x1 - 6, 300, stroke='c')
f.text(x1, 62, 'Once, when it goes away', size=12, fill='mute', weight=700, mono=False)
for i, (n, d) in enumerate([('OnDisable', 'unsubscribe'), ('OnDestroy', 'final clean-up')]):
    y = 270 + i * 56 - 56 + 56
    f.rect(x1, y - 30, 160, 44, fill='c', stroke='c', op=.13, r=8)
    f.text(x1 + 12, y - 11, n + '()', size=13, weight=700)
    f.text(x1 + 12, y + 5, d, size=11, fill='mute', mono=False)
f.text(x1, 120, 'Destroy(gameObject),', size=11.5, fill='mute', mono=False)
f.text(x1, 136, 'SetActive(false) or', size=11.5, fill='mute', mono=False)
f.text(x1, 152, 'leaving the scene', size=11.5, fill='mute', mono=False)
f.text(20, 400, 'Time.deltaTime = seconds since the last frame (Update).  Time.fixedDeltaTime = 0.02 s by default (FixedUpdate).', size=12, fill='mute', mono=False)
f.save('b3-loop')
