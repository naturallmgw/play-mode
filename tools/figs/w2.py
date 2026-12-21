from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Where the light in a frame comes from', size=15, weight=700, mono=False)
# layers stacked left to right
cols = [
 (20, 'Direct light', 'sun and lamps; real-time\nshadows', 'y'),
 (195, 'Indirect light', 'baked GI, light probes\nfor moving objects', 'w'),
 (370, 'Reflections', 'reflection probes,\nsky as fallback', 'c'),
 (545, 'Atmosphere', 'fog, sky colour,\nambient light', 'p'),
 (720, 'Post-processing', 'volumes: bloom, colour\ngrading, vignette', 'a'),
]
for x, t, s, c in cols:
    f.rect(x, 60, 160, 110, fill=c, stroke=c, op=.15, r=10)
    f.text(x + 80, 86, t, size=13, weight=700, anchor='middle', fill=c, mono=False)
    for i, line in enumerate(s.split('\n')):
        f.text(x + 80, 112 + i * 17, line, size=11, anchor='middle', fill='mute', mono=False)
for x in (180, 355, 530, 705):
    f.arrow(x, 115, x + 15, 115, stroke='mute')
# noon vs dusk preset bar
f.text(20, 215, 'One script blends two presets', size=13, weight=700, mono=False)
f.rect(20, 230, 380, 36, fill='y', stroke='y', op=.25, r=8)
f.text(210, 253, 'Noon: high white sun, blue ambient, light fog', size=11, anchor='middle', mono=False)
f.rect(500, 230, 380, 36, fill='a', stroke='a', op=.25, r=8)
f.text(690, 253, 'Dusk: low orange sun, purple ambient, thick fog', size=11, anchor='middle', mono=False)
f.line(400, 248, 500, 248, stroke='ink', sw=2)
f.circle(450, 248, 7, fill='ink', stroke='ink')
f.text(450, 290, 't = 0.5', size=11, anchor='middle', fill='mute')
f.text(20, 335, 'Mood is mostly colour and contrast: change the sun angle, the ambient colour and the fog together, then finish with post-processing.', size=12, fill='mute', mono=False)
f.save('w2-lighting')
