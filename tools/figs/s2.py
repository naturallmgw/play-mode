from svg import Fig
f = Fig(900, 370)
f.text(20, 28, 'One project, one build profile per platform', size=15, weight=700, mono=False)
f.box(330, 50, 240, 60, 'Your project', col='p', sub='scenes, scripts, assets')
cols = [(20, 'Windows', 'c', ['MyGame.exe + MyGame_Data', 'zip the whole folder', 'Mono or IL2CPP', 'easiest to test']),
        (320, 'Android', 'w', ['APK: install on your phone', 'AAB: what Google Play wants', 'IL2CPP + ARM64 required', 'signed with your keystore']),
        (620, 'Web (WebGL)', 'a', ['index.html + Build folder', 'runs in the browser', 'no threads, limited memory', 'sound starts after a click'])]
for x, t, c, lines in cols:
    f.arrow(450, 112, x+130, 150, stroke='mute')
    f.rect(x, 152, 260, 150, fill=c, stroke=c, op=.13, r=10)
    f.text(x+130, 178, t, size=13, weight=700, anchor='middle', fill=c, mono=False)
    for i, l in enumerate(lines):
        f.text(x+18, 206 + i*22, '\u2022 ' + l, size=11, mono=False)
f.text(20, 335, 'A development build adds the profiler connection and on-screen error logs; a release build leaves them out.', size=12, fill='mute', mono=False)
f.text(20, 356, 'The same code can still behave differently per platform with #if UNITY_WEBGL, UNITY_ANDROID and so on.', size=12, fill='mute', mono=False)
f.save('s2-builds')
