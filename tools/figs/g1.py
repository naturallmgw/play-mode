from svg import Fig
import math
f = Fig(900, 450)
f.text(20, 28, 'A menu is a scene of UI whose buttons call your methods', size=15, weight=700, mono=False)
# mock screen
f.rect(20, 50, 330, 230, fill='panel', stroke='line', r=10)
f.text(185, 92, 'MY FIRST GAME', size=17, anchor='middle', weight=700)
for i, lab in enumerate(['Play', 'Settings', 'Quit']):
    y = 116 + i * 48
    f.rect(105, y, 160, 36, fill='g' if i == 0 else 'none', stroke='g', op=.3 if i == 0 else 1, r=8)
    f.text(185, y + 23, lab, size=13.5, anchor='middle', weight=700, mono=False)
f.text(275, 139, '← selected', size=11, fill='g', mono=False)
f.text(30, 300, 'MainMenu scene: Canvas → MainPanel, SettingsPanel', size=12, fill='mute', mono=False)
# flow
x0 = 390
steps = [('Button.onClick', 'the Inspector or code says what to call', 'g'), ('MainMenu.Play()', 'your public method', 'p'), ('LoadSceneAsync("Game")', 'loads in the background, shows progress', 'a'), ('Game scene', 'the menu scene is unloaded', 'b')]
for i, (a, b, col) in enumerate(steps):
    y = 54 + i * 60
    f.rect(x0, y, 300, 44, fill=col, stroke=col, op=.13, r=8)
    f.text(x0 + 12, y + 19, a, size=12.5, weight=700)
    f.text(x0 + 12, y + 35, b, size=11, fill='mute', mono=False)
    if i < 3: f.arrow(x0 + 150, y + 44, x0 + 150, y + 58)
# settings side
f.rect(720, 54, 160, 44, fill='c', stroke='c', op=.13, r=8); f.text(732, 73, 'Settings sliders', size=12.5, weight=700); f.text(732, 89, 'volume, sensitivity', size=11, fill='mute', mono=False)
f.rect(720, 124, 160, 44, fill='c', stroke='c', op=.13, r=8); f.text(732, 143, 'PlayerPrefs', size=12.5, weight=700); f.text(732, 159, 'saved between runs', size=11, fill='mute', mono=False)
f.rect(720, 194, 160, 44, fill='c', stroke='c', op=.13, r=8); f.text(732, 213, 'AudioMixer', size=12.5, weight=700); f.text(732, 229, 'volume in decibels', size=11, fill='mute', mono=False)
f.arrow(800, 98, 800, 122); f.arrow(800, 168, 800, 192)
# decibel curve
gx, gy, gw, gh = 420, 330, 420, 90
f.line(20, 316, 880, 316)
f.text(20, 344, 'A slider from 0 to 1 is not a volume in decibels', size=12.5, weight=700, mono=False)
f.lines(20, 366, ['Mixers work in decibels: 0 dB is full volume, -80 dB is silent.', 'Hearing is logarithmic, so a linear slider feels', 'all-or-nothing. dB = 20 × log10(slider) feels even.'], size=12, fill='mute', mono=False)
f.line(gx, gy, gx, gy + gh, stroke='mute'); f.line(gx, gy + gh, gx + gw, gy + gh, stroke='mute')
pts = []
for i in range(1, 101):
    v = i / 100
    db = max(-80, 20 * math.log10(v))
    pts.append((gx + gw * v, gy + gh * (db / -80)))
f.path('M ' + ' L '.join(f'{x:.1f} {y:.1f}' for x, y in pts), stroke='c', sw=2.5)
f.text(gx - 8, gy + 6, '0 dB', size=10.5, anchor='end', fill='mute')
f.text(gx - 8, gy + gh, '-80', size=10.5, anchor='end', fill='mute')
f.text(gx + gw, gy + gh + 16, 'slider 1', size=10.5, anchor='end', fill='mute', mono=False)
f.circle(gx + gw * .5, gy + gh * (6.02 / 80), 4, fill='c', stroke='c'); f.text(gx + gw * .5 + 8, gy + gh * (6.02 / 80) + 22, 'slider 0.5 gives about -6 dB', size=10.5, fill='c', mono=False)
f.save('g1-menu')
