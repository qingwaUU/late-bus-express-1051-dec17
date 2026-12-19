# Long-Distance Relationship With My Car

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/qingwaUU/late-bus-express-1051-dec17/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/qingwaUU/late-bus-express-1051-dec17/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

> Sorry I'm late — I parked on Level 3, came back on Level 5, and spent twenty minutes in a long-distance relationship with my car.

## Why it works

The Level 3 / Level 5 mismatch is instantly visual: almost everyone has
stood in a parking garage, keys in hand, scanning identical rows of cars
on the wrong floor while insisting the car was *right here*. The joke
needs no setup because the reader supplies the fluorescent lights and
the slow, sinking walk back to the stairwell.

"Long-distance relationship" does double duty. It is literal — driver
and car really are separated by two floors of concrete — and emotional,
borrowing the language of pining lovers for the most mundane separation
imaginable. That upgrade from "I lost my car" to "we are apart, and it
hurts" is where the laugh lives.

The twenty minutes matters, too. It sizes the lateness believably:
long enough to explain being properly late, short enough that nobody
asks why a search party was not called. And the blame lands on the
architecture, not on laziness or a hangover, so it is a harmless excuse
to actually tell a boss.

Finally, the garage lane is fresh. Alarm-clock, cat-on-the-keyboard, and
GPS-sent-me-to-the-wrong-city excuses are worn smooth from reuse; losing
a car you parked yourself, in a building designed for finding it again,
still feels specific and true.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

The script uses only the Python 3 standard library, is fully
deterministic (no network, no randomness), and validates the entry
before writing it. The line is 129 characters, within the 140-character
cap. Output goes to `entry.txt` inside the directory named by the
`MAKEFUN_OUTPUT_DIR` environment variable, defaulting to `/output`;
if that directory cannot be created or written, the script falls back
to a local `output/` directory relative to the current working
directory. The line is also printed to stdout.

## License

Released under the MIT License.
