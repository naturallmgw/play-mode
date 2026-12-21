from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'UI Toolkit splits a screen into structure, style and behaviour', size=15, weight=700, mono=False)
cols = [('UXML', 'structure', 'p', ['<ui:VisualElement name="menu">', '  <ui:Label text="Play Mode" />', '  <ui:Button name="play" />', '  <ui:Button name="quit" />', '</ui:VisualElement>'], 'like HTML'),
        ('USS', 'style', 'a', ['.menu-button {', '  font-size: 28px;', '  background-color: #223;', '}', '.menu-button:hover { ... }'], 'like CSS'),
        ('C#', 'behaviour', 'g', ['var root = doc.rootVisualElement;', 'root.Q<Button>("play")', '    .clicked += Play;', '', ''], 'like JavaScript')]
for i, (t, sub, col, lines, like) in enumerate(cols):
    x = 20 + i * 290
    f.rect(x, 50, 270, 200, fill=col, stroke=col, op=.08, r=8)
    f.text(x + 14, 76, t, size=14, weight=700, mono=False)
    f.text(x + 70, 76, sub, size=11, fill='mute', mono=False)
    for k, l in enumerate(lines): f.text(x + 14, 104 + k * 22, l, size=10.5)
    f.text(x + 14, 236, like, size=11, fill='mute', mono=False)
f.text(20, 290, 'uGUI (lessons 5-1 to 5-3): a GameObject per element, styled one by one in the Inspector. Great for in-world UI and effects.', size=11.5, fill='mute', mono=False)
f.text(20, 312, 'UI Toolkit: one UIDocument, styles shared by class like a website. Great for menus and lots of screens.', size=11.5, fill='mute', mono=False)
f.text(20, 334, 'Both can live in the same game.', size=11.5, fill='mute', mono=False)
f.save('g9-uitoolkit')
