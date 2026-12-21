from svg import Fig
f = Fig(900, 390)
f.text(20, 28, 'Read the error from the top; the first line that is yours is where to look', size=15, weight=700, mono=False)
f.rect(20, 48, 560, 196, fill='panel', stroke='line', r=10)
f.text(36, 70, 'Console', size=12, fill='mute', weight=700)
f.rect(32, 80, 536, 50, fill='bad', stroke='bad', op=.1, r=6)
f.text(44, 100, 'NullReferenceException: Object reference not set', size=12, weight=700, fill='bad')
f.text(44, 118, 'to an instance of an object', size=12, weight=700, fill='bad')
lines = [('ScoreZone.OnTriggerEnter (UnityEngine.Collider other)', '(at Assets/Scripts/ScoreZone.cs:31)', True),
         ('UnityEngine.Physics.Simulate ...', '', False)]
f.text(44, 156, 'Stack trace (most recent call first):', size=11, fill='mute', mono=False)
f.text(44, 178, lines[0][0], size=11.5, weight=700); f.text(44, 196, lines[0][1], size=11.5, fill='p', weight=700)
f.text(44, 220, lines[1][0], size=11.5, fill='mute')
f.text(590, 104, '1. what went wrong', size=11.5, fill='bad', mono=False)
f.text(590, 186, '2. your file and line:', size=11.5, fill='p', mono=False)
f.text(590, 202, 'double-click the message', size=11.5, fill='mute', mono=False)
f.text(590, 218, 'to open it there', size=11.5, fill='mute', mono=False)
f.text(590, 236, '3. Unity\'s own code: skip', size=11.5, fill='mute', mono=False)
# ladder
f.line(20, 268, 880, 268)
f.text(20, 294, 'Reach for the next tool only when the one before isn\'t enough', size=12.5, weight=700, mono=False)
steps = [('Read it', 'the error and line', 'bad'), ('Log it', 'Debug.Log the values', 'a'), ('See it', 'DrawRay, Gizmos', 'w'), ('Stop it', 'breakpoints, step', 'p'), ('Measure it', 'Profiler, Frame Debugger', 'g')]
for i, (a, b, col) in enumerate(steps):
    x = 20 + i * 174
    y = 312 + (4 - i) * 0
    f.rect(x, y, 160, 56, fill=col, stroke=col, op=.12, r=8)
    f.text(x + 12, y + 23, a, size=12.5, weight=700)
    f.text(x + 12, y + 42, b, size=11, fill='mute', mono=False)
    if i < 4: f.arrow(x + 160, y + 28, x + 172, y + 28)
f.save('b10-debugging')
