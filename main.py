import os

ENTRY = """COLD EMAIL FORMULA - fill every [bracket] (2 min), delete this line, send.

SUBJECT (pick one):
1. [company]: [outcome] without [usual cost]
2. quick idea for [team]'s [painful metric]
3. saw [trigger] - one thought

Hi [first name],

Saw [company] [specific trigger: hiring/launch/expansion]. Teams at that stage usually lose [painful metric] to [specific bottleneck] - [product] fixes that by [mechanism in 6 words], e.g. [customer type] cut [metric] by [result] in [timeframe].
No trigger handy? Swap line one for: "Most [role]s I talk to are wrestling with [bottleneck] right now."

I made a 3-line teardown of how [company] could do the same - yours either way.
Want me to send it here?

- [your name], [product]

FOLLOW-UP (3 days later):
[First name] - floating this up with one addition: [new example/objection answer in one line]. Still happy to send the teardown, or should I close the loop?
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
