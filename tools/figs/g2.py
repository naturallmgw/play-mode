from svg import Fig
f = Fig(900, 360)
f.text(20, 28, 'Time.timeScale = 0 freezes game time, not the game', size=15, weight=700, mono=False)
f.rect(20, 50, 420, 250, fill='c', stroke='c', op=.07, r=8)
f.text(36, 76, 'Stops', size=13, weight=700, mono=False, fill='c')
stops = ['Time.deltaTime is 0, so movement \u00d7 deltaTime stops', 'Physics: FixedUpdate stops running', 'WaitForSeconds never finishes', 'Animators on Normal update mode', 'Particles (unless set to unscaled time)', 'Time.time stops counting']
for i, t in enumerate(stops): f.text(36, 104 + i * 30, '\u2022 ' + t, size=12, mono=False)
f.rect(460, 50, 420, 250, fill='w', stroke='w', op=.08, r=8)
f.text(476, 76, 'Keeps going', size=13, weight=700, mono=False, fill='w')
goes = ['Update still runs every frame', 'Input: mouse look that ignores deltaTime still turns!', 'Audio, unless AudioListener.pause is set', 'UI clicks, and Animators on Unscaled Time', 'WaitForSecondsRealtime, unscaledDeltaTime', 'Coroutines waiting a frame (yield return null)']
for i, t in enumerate(goes): f.text(476, 104 + i * 30, '\u2022 ' + t, size=12, mono=False)
f.text(20, 330, 'So a pause menu sets timeScale, pauses audio, and switches the player\u2019s input off, all three.', size=12.5, fill='mute', mono=False)
f.save('g2-pause')
