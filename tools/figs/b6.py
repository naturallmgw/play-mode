from svg import Fig
f = Fig(900, 440)
f.text(20, 28, 'Colliders give shape; a Rigidbody lets physics move it', size=15, weight=700, mono=False)
# three body types
kinds = [('Static collider', 'Collider, no Rigidbody', 'walls, floors, the alley', 'never moves', 'mute'),
         ('Dynamic Rigidbody', 'Collider + Rigidbody', 'ball, pins, crates', 'gravity and forces move it', 'w'),
         ('Kinematic Rigidbody', 'Is Kinematic ticked', 'doors, platforms, a sweeper', 'your code moves it; it pushes others', 'p')]
for i, (n, a, b, c, col) in enumerate(kinds):
    y = 52 + i * 78
    f.rect(20, y, 330, 66, fill=col if col != 'mute' else 'panel', stroke=col if col != 'mute' else 'line', op=.12 if col != 'mute' else 1, r=8)
    f.text(34, y + 21, n, size=13, weight=700)
    f.text(34, y + 39, a + ' · ' + b, size=11, fill='mute', mono=False)
    f.text(34, y + 55, c, size=11, fill='ink', mono=False)
# message grid
x0, y0 = 400, 52
f.text(x0, y0 + 8, 'Does OnCollisionEnter happen?', size=12.5, weight=700, mono=False)
cols = ['Static', 'Dynamic', 'Kinematic']
for j, cname in enumerate(cols):
    f.text(x0 + 150 + j * 100, y0 + 36, cname, size=11.5, anchor='middle', fill='mute', weight=700)
grid = [['no', 'yes', 'no'], ['yes', 'yes', 'yes'], ['no', 'yes', 'no']]
for i, rname in enumerate(cols):
    y = y0 + 50 + i * 40
    f.text(x0 + 90, y + 24, rname, size=11.5, anchor='end', fill='mute', weight=700)
    for j in range(3):
        v = grid[i][j]
        f.rect(x0 + 104 + j * 100, y, 92, 34, fill='ok' if v == 'yes' else 'panel', stroke='ok' if v == 'yes' else 'line', op=.15 if v == 'yes' else 1, r=6)
        f.text(x0 + 150 + j * 100, y + 22, v, size=12, anchor='middle', weight=700 if v == 'yes' else 400, fill='ink' if v == 'yes' else 'mute')
f.text(x0, y0 + 190, 'At least one of the two needs a dynamic Rigidbody.', size=11.5, fill='mute', mono=False)
f.text(x0, y0 + 207, 'Triggers (Is Trigger ticked) only need a Rigidbody on', size=11.5, fill='mute', mono=False)
f.text(x0, y0 + 224, 'either side, and report OnTriggerEnter instead.', size=11.5, fill='mute', mono=False)
# bottom: the frame
f.line(20, 300, 880, 300)
f.text(20, 326, 'Where the code goes', size=12.5, weight=700, mono=False)
row = [('Update', 'read input, decide', 'p'), ('FixedUpdate', 'AddForce, MovePosition, velocity', 'w'), ('physics step', 'move, detect contacts', 'mute'), ('OnCollision… / OnTrigger…', 'react: score, sound, damage', 'a')]
for i, (a, b, col) in enumerate(row):
    x = 20 + i * 218
    f.rect(x, 340, 200, 56, fill=col if col != 'mute' else 'panel', stroke=col if col != 'mute' else 'line', op=.12 if col != 'mute' else 1, r=8)
    f.text(x + 12, 362, a, size=12, weight=700)
    f.text(x + 12, 382, b, size=11, fill='mute', mono=False)
    if i < 3: f.arrow(x + 200, 368, x + 216, 368)
f.text(20, 424, 'Move a Rigidbody with forces or MovePosition, never by setting transform.position: that teleports it through things.', size=12, fill='mute', mono=False)
f.save('b6-physics')
