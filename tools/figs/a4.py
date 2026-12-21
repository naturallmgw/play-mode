from svg import Fig
f = Fig(900, 420)
f.text(20, 28, 'One enemy, three ways to organise its decisions', size=15, weight=700, mono=False)
# col 1 enum switch
f.text(20, 60, '1. Enum and switch', size=12.5, weight=700, mono=False)
f.rect(20, 72, 250, 250, fill='panel', stroke='line', op=1, r=6)
code = ['switch (state)', '{', '  case Patrol:', '    if (sees) state = Chase;', '    ...', '  case Chase:', '    if (close) state = Attack;', '    ...', '  case Attack: ...', '  case Search: ...', '}']
for i, l in enumerate(code): f.text(32, 96 + i * 20, l, size=11.5)
f.text(20, 344, 'All in one file. Fine for 3\u20135 states;', size=11, fill='mute', mono=False)
f.text(20, 360, 'grows tangled after that.', size=11, fill='mute', mono=False)
# col 2 state graph
x = 310
f.text(x, 60, '2. State classes + transitions', size=12.5, weight=700, mono=False)
pos = {'Patrol': (x, 90), 'Chase': (x + 150, 90), 'Search': (x, 220), 'Attack': (x + 150, 220)}
for n, (bx, by) in pos.items(): f.box(bx, by, 110, 40, n, col='a', size=12)
f.arrow(x + 110, 110, x + 148, 110); f.text(x + 112, 102, 'sees', size=10, fill='mute')
f.arrow(x + 205, 130, x + 205, 218); f.text(x + 210, 178, 'close', size=10, fill='mute')
f.arrow(x + 150, 240, x + 112, 240); f.text(x + 114, 262, 'lost', size=10, fill='mute')
f.arrow(x + 55, 218, x + 55, 132); f.text(x + 8, 178, 'gave up', size=10, fill='mute')
f.box(x + 40, 290, 150, 34, 'Dead (from any)', col='c', size=11.5)
f.text(x, 344, 'Each state is a small class with', size=11, fill='mute', mono=False)
f.text(x, 360, 'Enter, Tick, Exit. Transitions in one table.', size=11, fill='mute', mono=False)
# col 3 behaviour tree
x = 620
f.text(x, 60, '3. Behaviour tree', size=12.5, weight=700, mono=False)
f.box(x + 85, 78, 100, 32, '? Selector', col='g', size=11.5)
kids = [('dead?', x), ('sees? \u2192 fight', x + 70), ('remember? \u2192 go', x + 145), ('patrol', x + 215)]
for i, (k, kx) in enumerate([('\u2192 dead', x - 5), ('\u2192 sees', x + 62), ('\u2192 memory', x + 130), ('patrol', x + 205)]):
    f.line(x + 135, 110, kx + 30, 150, stroke='line')
    f.box(kx, 150, 64, 30, k, col='w' if i < 3 else 'p', size=10.5)
f.line(x + 92, 180, x + 70, 220, stroke='line'); f.line(x + 92, 180, x + 120, 220, stroke='line')
f.box(x + 40, 220, 60, 28, 'close?', col='w', size=10)
f.box(x + 108, 220, 64, 28, 'chase', col='p', size=10)
f.line(x + 70, 248, x + 70, 270, stroke='line')
f.box(x + 40, 270, 60, 28, 'attack', col='p', size=10)
f.text(x, 344, 'Tried top to bottom every tick:', size=11, fill='mute', mono=False)
f.text(x, 360, 'the first branch that applies wins.', size=11, fill='mute', mono=False)
f.line(20, 380, 880, 380)
f.text(20, 404, '\u2192 is a Sequence (all must succeed), ? is a Selector (first that succeeds). Same behaviour in all three.', size=12, fill='mute', mono=False)
f.save('a4-decisions')
