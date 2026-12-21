from svg import Fig
f = Fig(900, 365)
f.text(20, 28, 'Look, find, prompt, use: one interface for every interactable thing', size=15, weight=700, mono=False)
# camera ray
f.circle(60, 170, 16, fill='p', stroke='p'); f.text(60, 205, 'camera', size=11, anchor='middle', fill='mute', mono=False)
f.arrow(78, 168, 300, 150, stroke='p', sw=2)
f.text(110, 140, 'ray, 3 m, Interactable layer', size=11, fill='p')
f.rect(300, 110, 70, 90, fill='a', stroke='a', op=.15, r=6); f.text(335, 160, 'Door', size=12, anchor='middle', weight=700)
f.rect(286, 220, 120, 30, fill='panel', stroke='line', r=6); f.text(346, 240, '[E] Open door', size=11.5, anchor='middle')
f.text(286, 272, 'prompt from the thing itself', size=11, fill='mute', mono=False)
# interface box
x0 = 450
f.rect(x0, 56, 430, 116, fill='g', stroke='g', op=.1, r=10)
f.text(x0 + 16, 80, 'interface IInteractable', size=13, weight=700)
f.lines(x0 + 16, 104, ['string Prompt { get; }        // "Open door"', 'bool CanInteract(Interactor who);', 'void Interact(Interactor who);'], size=11.5, gap=20)
impls = [('Door', 'opens or closes'), ('Key', 'picked up'), ('Switch', 'calls an event'), ('LockedDoor', 'needs a key')]
for i, (a, b) in enumerate(impls):
    x = x0 + i * 108
    f.rect(x, 210, 100, 56, fill='a', stroke='a', op=.12, r=8)
    f.text(x + 50, 233, a, size=12, anchor='middle', weight=700)
    f.text(x + 50, 251, b, size=10.5, anchor='middle', fill='mute', mono=False)
    f.arrow(x + 50, 208, x + 50, 190, stroke='g')
f.line(20, 296, 880, 296)
f.text(20, 322, 'The Interactor (on the player) never needs to know what a door or a key is. It only knows "this thing can be', size=12, fill='mute', mono=False)
f.text(20, 340, 'interacted with". Add a lever, a chest or a vending machine later: implement the interface, and it just works.', size=12, fill='mute', mono=False)
f.save('p6-interaction')
