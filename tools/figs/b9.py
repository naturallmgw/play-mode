from svg import Fig
f = Fig(900, 385)
f.text(20, 28, 'What you see = surface (material) × light, plus what the light bounces', size=15, weight=700, mono=False)
# material
f.rect(20, 50, 280, 250, fill='p', stroke='p', op=.08, r=12)
f.text(34, 74, 'Material: URP/Lit', size=12.5, weight=700)
props = [('Base Map', 'colour and texture'), ('Metallic', '0 = plastic, wood · 1 = metal'), ('Smoothness', '0 = matte · 1 = mirror-like'),
         ('Normal Map', 'fake bumps and grooves'), ('Emission', 'glows by itself, needs no light')]
for i, (a, b) in enumerate(props):
    y = 96 + i * 40
    f.text(34, y, a, size=12, weight=700); f.text(34, y + 16, b, size=11, fill='mute', mono=False)
# lights
x0 = 330
f.rect(x0, 50, 260, 250, fill='a', stroke='a', op=.08, r=12)
f.text(x0 + 14, 74, 'Lights', size=12.5, weight=700)
lights = [('Directional', 'the sun: one direction, everywhere'), ('Point', 'a bulb: all ways, up to a range'), ('Spot', 'a torch: a cone'), ('Area (baked only)', 'a window, a panel')]
for i, (a, b) in enumerate(lights):
    y = 96 + i * 44
    f.text(x0 + 14, y, a, size=12, weight=700); f.text(x0 + 14, y + 16, b, size=11, fill='mute', mono=False)
f.text(x0 + 14, 282, 'Mode: Realtime · Mixed · Baked', size=11, fill='a')
# environment
x1 = 620
f.rect(x1, 50, 260, 250, fill='w', stroke='w', op=.08, r=12)
f.text(x1 + 14, 74, 'Environment', size=12.5, weight=700)
env = [('Skybox', 'the background, and its colour'), ('Ambient light', 'soft fill from the sky'), ('Reflections', 'what shiny things mirror'), ('Baked GI', 'light bounced off walls,'), ('', 'worked out ahead of time')]
for i, (a, b) in enumerate(env):
    y = 96 + i * 40 - (24 if i == 4 else 0)
    if a: f.text(x1 + 14, y, a, size=12, weight=700)
    f.text(x1 + 14, y + 16, b, size=11, fill='mute', mono=False)
f.text(306, 180, '×', size=22, anchor='middle', fill='mute', weight=700)
f.text(606, 180, '+', size=22, anchor='middle', fill='mute', weight=700)
f.line(20, 322, 880, 322)
f.text(20, 348, 'Realtime lights cost every frame and cast moving shadows. Baked light costs nothing while playing but never changes;', size=12, fill='mute', mono=False)
f.text(20, 366, 'it is stored in lightmaps for Static objects. Mixed does both: baked bounce, realtime shadows from moving things.', size=12, fill='mute', mono=False)
f.save('b9-lighting')
