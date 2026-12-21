from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'The inventory is data; the grid on screen only shows it', size=15, weight=700, mono=False)
f.text(20, 62, 'ItemDefinition assets', size=12.5, weight=700, mono=False)
for i, (n, sub) in enumerate([('Potion', 'stacks to 5, Use heals'), ('Rifle ammo', 'stacks to 60'), ('Brass key', 'stacks to 1')]):
    f.box(20, 76 + i * 56, 200, 44, n, col='p', size=12, sub=sub)
f.text(300, 62, 'Inventory (plain C# model)', size=12.5, weight=700, mono=False)
cells = [('Potion', '3'), ('Rifle ammo', '45'), ('', ''), ('Brass key', '1'), ('Potion', '5'), ('', '')]
for i, (n, c) in enumerate(cells):
    x = 300 + (i % 3) * 90; y = 76 + (i // 3) * 74
    f.rect(x, y, 82, 64, fill='a' if n else 'none', stroke='a' if n else 'line', op=.12, r=6)
    if n:
        f.text(x + 41, y + 30, n, size=10.5, anchor='middle', mono=False)
        f.text(x + 74, y + 56, c, size=11, anchor='end', weight=700)
f.text(300, 246, 'slots[6]: an item and a count each', size=10.5, fill='mute', mono=False)
f.arrow(222, 120, 296, 120)
f.text(232, 112, 'refers to', size=10, fill='mute', mono=False)
f.text(620, 62, 'InventoryView (UI)', size=12.5, weight=700, mono=False)
for i in range(6):
    x = 620 + (i % 3) * 82; y = 76 + (i // 3) * 74
    f.rect(x, y, 74, 64, fill='panel', stroke='line', op=1, r=6)
f.arrow(572, 120, 616, 120)
f.text(560, 100, 'Changed', size=10, fill='mute')
f.path('M 690 230 C 690 290, 520 290, 520 222', stroke='c', dash='4 4', arrow=True)
f.text(560, 300, 'drag and drop calls Move(from, to)', size=11, anchor='middle', fill='c', mono=False)
f.line(20, 326, 880, 326)
f.text(20, 352, 'Add fills matching stacks first, then empty slots, and returns what didn\u2019t fit.', size=12, fill='mute', mono=False)
f.text(20, 372, 'The model can be saved, tested and shown by any UI; the UI only asks it to change.', size=12, fill='mute', mono=False)
f.save('g7-inventory')
