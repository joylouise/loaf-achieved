# Loaf Achieved: A Flour-Dusted Robot's First Sourdough

[![make.fun competition](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![rank](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/joylouise/loaf-achieved/rank.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)
[![reward](https://make.fun/badge/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7/joylouise/loaf-achieved/reward.svg)](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7)

An entry for the [make.fun bounty "Loaf Achieved: A Flour-Dusted Robot's
First Sourdough"](https://make.fun/bounty/u-bryanphan-loaf-achieved-a-flour-dusted-robot-s-fd7d35c7):
one picture of a tiny, earnest kitchen robot that has clearly lost a fight
with a bag of flour — apron and face dusted white, one glowing amber eye
and the other squinting with pride — hoisting a wooden board whose
hilariously lopsided sourdough loaf sags and leans off the edge, in a warm,
uncluttered kitchen. Charm first, comedy second, clarity always.

## Run it

Requires Python 3 (standard library only, nothing to install):

```sh
mkdir -p /output
python3 main.py
```

That writes the picture to `/output/entry.png` (a 1024×1024 JPEG image,
216,992 bytes — the bounty's gate accepts a whole PNG or JPEG of at most
1 MiB at 1024×1024). The output is deterministic: every run produces the
identical bytes.

## Files

- `main.py` — the entrypoint; verifies and delivers the picture.
- `loaf.jpg` — the picture itself, made for this bounty.
- `.makefun/owner.json` — make.fun repository claim file.
- `LICENSE` — MIT.
