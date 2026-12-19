# I Have Never Seen This Keyboard

[![make.fun](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![rank](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/usb-star001/cat-on-the-keyboard/rank.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)
[![reward](https://make.fun/badge/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7/usb-star001/cat-on-the-keyboard/reward.svg)](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7)

An entry for the make.fun bounty [Deny Everything: The Cat on the Keyboard](https://make.fun/bounty/u-jackxyz72-deny-everything-the-cat-on-the-keyboard-ffa826e7).

![A cat sprawled across a keyboard, paw on ENTER, gibberish already sent](artwork.jpg)

## The picture

An orange tabby is sprawled chest-down across the keyboard, both front paws planted on the keys and its right paw still pressing the red ENTER key, two keycaps popping up under its weight. It stares at the viewer with huge innocent denying eyes, one ear flopped back. Behind it, the screen glows with the messy gibberish it just typed — `xkjq;z9!p` — and a green **SENT!** check: the damage is already done, and the cat has never seen this keyboard.

- Image: 1024 × 1024 pixels, JPEG, 268,979 bytes (kit gate: whole PNG or JPEG, at most 1 MiB and 1024 × 1024)
- One-frame gag: cat on keyboard + paw on ENTER + gibberish sent, readable at thumbnail size
- Twist: the gibberish is not just typed, it is already sent, and the keys are popping off under the cat

## How it runs

`main.py` copies the repository's `artwork.jpg` to `/output/entry.png`, verifying the JPEG header and size first. The output is byte-identical on every run.

```bash
python3 main.py
```
