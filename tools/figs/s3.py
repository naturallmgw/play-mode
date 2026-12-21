from svg import Fig
f = Fig(900, 380)
f.text(20, 28, 'Three storefronts, from easiest to hardest', size=15, weight=700, mono=False)
stores = [
 (20, 'itch.io', 'w', 'Free; minutes to go live', ['Make a project page', 'Upload a zip or a web build', 'Or push new versions with butler', 'Set a price or pay-what-you-want', 'Great for jams, demos, first games']),
 (315, 'Steam', 'p', 'Per-game fee; weeks of setup', ['Steamworks account and tax forms', 'Store page with capsule art, trailer', 'Upload builds to depots (SteamPipe)', 'Coming Soon page for wishlists', 'Review of page and build before launch']),
 (610, 'Google Play', 'a', 'One-time account fee; testing first', ['Play Console developer account', 'Signed AAB with rising version code', 'Store listing, content rating, data safety', 'Closed test first (new accounts)', 'Privacy policy link required']),
]
for x, name, c, sub, lines in stores:
    f.rect(x, 50, 270, 260, fill=c, stroke=c, op=.12, r=12)
    f.text(x+135, 80, name, size=15, weight=700, anchor='middle', fill=c, mono=False)
    f.text(x+135, 102, sub, size=11, anchor='middle', fill='mute', mono=False)
    for i, l in enumerate(lines):
        f.text(x+16, 135 + i*32, f'{i+1}. {l}', size=11.5, mono=False)
f.arrow(292, 180, 313, 180); f.arrow(587, 180, 608, 180)
f.text(20, 340, 'Every store needs the same basics: a good name and icon, 3 to 5 screenshots, a short video, and a clear one-line description.', size=12, fill='mute', mono=False)
f.text(20, 362, 'Fees, review times and testing rules change: always check the store\u2019s own current documentation.', size=12, fill='mute', mono=False)
f.save('s3-stores')
