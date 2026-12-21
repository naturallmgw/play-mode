from svg import Fig
f = Fig(900, 350)
f.text(20, 28, 'Systems talk through channels, not through each other', size=15, weight=700, mono=False)
f.text(20, 60, 'Everyone knows everyone', size=12.5, weight=700, mono=False, fill='c')
pos = {'Enemy': (40, 90), 'Score': (220, 90), 'Timer': (40, 230), 'HUD': (220, 230), 'GameManager': (120, 160)}
for n, (x, y) in pos.items(): f.box(x, y, 120 if n != 'GameManager' else 140, 36, n, col='c', size=11.5)
pairs = [((160, 108), (218, 108)), ((100, 126), (170, 158)), ((260, 126), (210, 158)), ((100, 228), (170, 196)), ((260, 228), (210, 196)), ((160, 248), (218, 248)), ((280, 126), (280, 228))]
for a, b in pairs: f.line(a[0], a[1], b[0], b[1], stroke='c', sw=1.3)
f.text(20, 300, 'Change one and three others break.', size=11, fill='mute', mono=False)
f.text(20, 318, 'Can\u2019t test the score without an enemy.', size=11, fill='mute', mono=False)
# right
x0 = 420
f.text(x0, 60, 'Channels in the middle', size=12.5, weight=700, mono=False, fill='w')
chans = [('EnemyKilled', 95), ('ScoreChanged', 150), ('TimeUp', 205), ('PlayerDied', 260)]
for n, y in chans:
    f.box(x0 + 170, y, 140, 34, n, col='w', size=11)
raisers = [('Enemy', 95), ('ScoreKeeper', 150), ('RoundTimer', 205), ('Player', 260)]
for n, y in raisers:
    f.box(x0, y, 120, 34, n, col='p', size=11)
    f.arrow(x0 + 120, y + 17, x0 + 168, y + 17)
listeners = [('ScoreKeeper', 95), ('Score text', 150), ('GameManager', 232)]
for n, y in listeners:
    f.box(x0 + 360, y, 110, 34, n, col='a', size=11)
f.arrow(x0 + 310, 112, x0 + 358, 112)
f.arrow(x0 + 310, 167, x0 + 358, 167)
f.arrow(x0 + 310, 222, x0 + 358, 245)
f.arrow(x0 + 310, 277, x0 + 358, 253)
f.text(x0, 330, 'raises \u2192 channel asset \u2192 listeners. Each side knows only the channel.', size=11, fill='mute', mono=False)
f.save('g8-events')
