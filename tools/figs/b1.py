from svg import Fig
f = Fig(900, 470)
f.text(20, 28, 'From nothing to a project: what you install, what you choose, what you get', size=15, weight=700, mono=False)
steps = [('Unity Hub', 'installs editors,', 'opens projects'), ('Unity 6 editor', 'an LTS version', '+ build modules'), ('New project', 'template:', 'Universal 3D'), ('The editor', 'your scene,', 'ready to edit')]
for i, (a, b, c) in enumerate(steps):
    x = 20 + i * 220
    f.rect(x, 50, 190, 86, fill='b', stroke='b', op=.12)
    f.text(x + 95, 80, a, size=14, anchor='middle', weight=700)
    f.text(x + 95, 102, b, size=12, anchor='middle', fill='mute', mono=False)
    f.text(x + 95, 120, c, size=12, anchor='middle', fill='mute', mono=False)
    if i < 3: f.arrow(x + 192, 93, x + 218, 93)
f.line(20, 162, 880, 162)
f.text(20, 192, 'Inside the project folder', size=14, weight=700, mono=False)
rows = [('MyGame/', '', 'ink', None),
        ('  Assets/', 'your scenes, scripts, models, sounds', 'ok', 'commit'),
        ('  Packages/', 'manifest.json: which packages you use', 'ok', 'commit'),
        ('  ProjectSettings/', 'physics, input, quality, tags and layers', 'ok', 'commit'),
        ('  Library/', 'imported copies of your assets: a cache', 'bad', 'never commit'),
        ('  Temp/  Logs/  obj/', 'made while the editor runs', 'bad', 'never commit'),
        ('  UserSettings/', 'your own window layout and choices', 'bad', 'never commit')]
for i, (name, what, col, tag) in enumerate(rows):
    y = 224 + i * 30
    f.text(30, y, name, size=13.5, weight=700 if i == 0 else 400)
    if what: f.text(250, y, what, size=12.5, fill='mute', mono=False)
    if tag:
        f.rect(560, y - 15, 104, 21, fill=col, stroke=col, op=.16, r=10)
        f.text(612, y - 1, tag, size=11.5, anchor='middle', fill=col, weight=700, mono=False)
f.rect(690, 200, 190, 208, fill='panel', stroke='line', r=10)
f.lines(704, 224, ['Every asset also gets a', '.meta file next to it.', '', 'It holds the asset\'s ID', '(a GUID). Scenes and', 'prefabs point at assets', 'by that ID, so the two', 'files always move and', 'commit together.'], size=12, mono=False)
f.text(20, 448, 'Delete Library and Unity rebuilds it the next time it opens the project: slow, but nothing is lost. Lose Assets and it is gone.', size=12.5, fill='mute', mono=False)
f.save('b1-project')
