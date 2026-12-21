from svg import Fig
f = Fig(900, 400)
f.text(20, 28, 'A scene is a tree of GameObjects; a GameObject is a bag of components', size=15, weight=700, mono=False)
# hierarchy
f.rect(20, 48, 280, 300, fill='panel', stroke='line', r=10)
f.text(36, 72, 'Hierarchy', size=12, fill='mute', weight=700)
rows = [(0, 'Room (scene)', 'mute'), (1, 'Directional Light', 'ink'), (1, 'Main Camera', 'ink'), (1, 'Level', 'ink'), (2, 'Floor', 'ink'),
        (2, 'Walls', 'ink'), (3, 'Wall_N', 'ink'), (3, 'Wall_S', 'ink'), (1, 'Table', 'b'), (2, 'Top', 'ink'), (2, 'Leg (×4)', 'ink'), (1, 'Player', 'ink')]
for i, (d, t, col) in enumerate(rows):
    y = 96 + i * 20.5
    x = 40 + d * 18
    if d: f.line(x - 10, y - 4, x - 3, y - 4, stroke='line')
    f.text(x, y, ('› ' if t in ('Level', 'Walls', 'Table') else '  ') + t, size=12, fill=col, weight=700 if col == 'b' else 400)
f.rect(32, 96 + 8 * 20.5 - 15, 256, 20, fill='b', stroke='b', op=.15, r=4)
f.text(36, 372, 'Children move, turn and scale', size=11.5, fill='mute', mono=False)
f.text(36, 388, 'with their parent.', size=11.5, fill='mute', mono=False)
f.arrow(300, 260, 352, 200, stroke='b')
# inspector
x0 = 360
f.rect(x0, 48, 260, 300, fill='panel', stroke='line', r=10)
f.text(x0 + 16, 72, 'Inspector: Table', size=12, fill='mute', weight=700)
comps = [('Transform', 'where, which way, how big', 'x'), ('Mesh Filter', 'which shape', 'p'), ('Mesh Renderer', 'draw it with a material', 'p'),
         ('Box Collider', 'a solid shape for physics', 'b'), ('Wobble (script)', 'your own behaviour', 'c')]
for i, (n, d, col) in enumerate(comps):
    y = 86 + i * 50
    f.rect(x0 + 12, y, 236, 42, fill=col, stroke=col, op=.12, r=6)
    f.text(x0 + 24, y + 18, n, size=12.5, weight=700)
    f.text(x0 + 24, y + 34, d, size=11, fill='mute', mono=False)
f.text(x0 + 16, 360, 'Add Component adds more', size=11.5, fill='mute', mono=False)
# right column: tags layers, prefab-free notes
x1 = 650
f.text(x1, 72, 'Every GameObject also has', size=12.5, weight=700, mono=False)
items = [('a name', 'for you; code rarely relies on it'), ('a tag', 'one label: "Player", "Enemy"'), ('a layer', 'one of 32: physics, cameras, rays'),
         ('active / inactive', 'switched off: no updates, not drawn'), ('static flags', 'never moves: lighting, batching')]
for i, (a, b) in enumerate(items):
    y = 100 + i * 44
    f.text(x1, y, a, size=12.5, weight=700)
    f.text(x1, y + 17, b, size=11, fill='mute', mono=False)
f.line(x1 - 14, 56, x1 - 14, 330, stroke='line')
f.save('b2-editor')
