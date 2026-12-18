# Solidarity From the Other Half

[![make.fun · u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![rank](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/qingwaUU/late-bus-express-1051-dec17/rank.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)
[![reward](https://make.fun/badge/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf/qingwaUU/late-bus-express-1051-dec17/reward.svg)](https://make.fun/bounty/u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-90-1758-one-line-the-funniest-excuse-for-4bdd24cf)

> Sorry I'm late: my dentist numbed half my face, and the other half refused to come to work alone.

## Why it works

The excuse runs in two beats. The first is entirely legitimate: a
dentist really has numbed half of the narrator's face, and the
evidence arrives with them -- the drooping cheek, the slurred
greeting, the coffee escaping from one corner of the mouth. The
second beat is the joke: the un-numbed half, faced with attending
work by itself, refused. That is solidarity as a lateness mechanism,
and the final word, "alone", is the sting -- a routine dental side
effect reframed as a small act of loyalty, with a whole unseen
negotiation in the morning mirror implied behind it. The line is
ridiculous and believable at once, which is what the brief asks for,
and it can be said out loud to a manager exactly as written: nobody
in the room is blamed, there is no confession of oversleeping, and
no catastrophe that invites a follow-up question. Just as
deliberately, it avoids the crowded excuse families of alarms that
never rang, GPS routes gone rogue, cats on keyboards, buses sailing
past stops and geese with territorial claims; half a face is fresher
comic territory than another vehicle that failed to stop.

## How to run

```bash
python3 main.py
cat /output/entry.txt
```

Running `main.py` validates that the entry is a single line of at
most 140 characters (this entry uses 97), writes it (with a trailing
newline) to `entry.txt` inside `MAKEFUN_OUTPUT_DIR` (default
`/output`, with a local `output/` fallback if that directory is
unwritable), and prints it to standard output. It uses only the
Python standard library, so there is nothing to install, and the
script is deterministic and safe to run repeatedly.

## License

MIT
