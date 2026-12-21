from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'Every sound goes through the mixer on its way to the speakers', size=15, weight=700, mono=False)
srcs = [('music A / B', 60), ('gunshots', 120), ('impacts', 165), ('footsteps', 210), ('menu clicks', 280)]
for n, y in srcs:
    f.box(20, y, 140, 34, n, col='p', size=11.5)
groups = [('Music', 77, 'g'), ('SFX', 182, 'a'), ('UI', 297, 'w')]
for n, y, col in groups:
    f.box(260, y - 20, 140, 40, n, col=col, size=13)
f.arrow(160, 77, 258, 77)
for y in (137, 182, 227): f.arrow(160, y, 258, 182)
f.arrow(160, 297, 258, 297)
f.box(500, 160, 150, 44, 'Master', col='c', size=13)
for y in (77, 182, 297): f.arrow(400, y, 498, 182)
f.text(575, 230, 'speakers', size=11, anchor='middle', fill='mute', mono=False)
# sliders
f.text(690, 70, 'Exposed parameters', size=12, weight=700, mono=False)
for i, n in enumerate(['MasterVolume', 'MusicVolume', 'SfxVolume']):
    y = 96 + i * 40
    f.text(690, y, n, size=11)
    f.rect(690, y + 8, 160, 6, fill='line', stroke='none', op=1, r=3)
    f.circle(690 + [130, 90, 110][i], y + 11, 7, fill='p', stroke='p')
f.text(690, 236, 'slider 0..1 \u2192 decibels:', size=11, fill='mute', mono=False)
f.text(690, 254, 'log10(v) \u00d7 20', size=11)
f.text(690, 290, 'Snapshot "Paused":', size=11, weight=700, mono=False)
f.text(690, 308, 'SFX muffled and quieter,', size=11, fill='mute', mono=False)
f.text(690, 324, 'blended to in 0.3 s', size=11, fill='mute', mono=False)
f.text(20, 350, 'Groups let players set music and effects separately, and let the game duck or muffle whole categories at once.', size=12, fill='mute', mono=False)
f.save('g5-mixer')
