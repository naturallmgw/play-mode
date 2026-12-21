from svg import Fig
f = Fig(900, 325)
f.text(20, 28, 'Three levels of editor tools, from one line to a whole window', size=15, weight=700, mono=False)
cols = [(20,'Attributes and drawers','p',['[Range], [Tooltip], [Header]','your own [MinMaxRange]','a PropertyDrawer draws one','field type everywhere']),
        (315,'Custom Inspector','w',['replaces one component\u2019s','Inspector: buttons, warnings,','and OnSceneGUI handles you','drag in the Scene view']),
        (610,'Editor window','a',['a whole panel of its own:','checks the open scene,','lists problems, selects','objects with one click'])]
for x,t,c,lines in cols:
    f.rect(x, 50, 270, 150, fill=c, stroke=c, op=.12, r=12)
    f.text(x+135, 78, t, size=13.5, weight=700, anchor='middle', fill=c, mono=False)
    for i,l in enumerate(lines):
        f.text(x+20, 108+i*24, l, size=11.5, mono=False)
f.text(20, 240, 'All editor code lives in a folder named Editor (or behind #if UNITY_EDITOR) and never ships in the game.', size=12, mono=False)
f.text(20, 264, 'Changes made by tools go through SerializedObject or Undo.RecordObject, so Ctrl+Z works and the scene saves.', size=12, fill='mute', mono=False)
f.text(20, 288, 'A tool earns its keep when it saves a minute you\u2019d otherwise spend a hundred times, or catches a mistake before players do.', size=12, fill='mute', mono=False)
f.save('g12-editor')
