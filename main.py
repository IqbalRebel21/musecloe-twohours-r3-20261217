#!/usr/bin/env python3
"""Pick one excuse text for a boss: two hours late, under 25 words.

Gate (from the bounty rules): /output/entry.txt is UTF-8 text of 1 to
180 characters; the brief also keeps every message under 25 words.
Judge brief, most important first: (1) reads as a text a worker fires
off to their boss after waking up 2 hours late, (2) funniest,
(3) most relatable oversleep panic, (4) most original, (5) believable
enough for a flustered person to really send.

Round 2's entry (a Google Maps detour past Mom's house, rank 914)
failed criterion 1: it was a commute story, not a waking-up panic,
and nobody overslept in it. Every candidate here starts from the
moment of waking up late, uses a different mechanism, and avoids the
stock alarm-did-not-go-off line the judge is briefed to penalize.
"""

# Round 2 entry, kept only as the bar the winner must clearly clear.
# Re-scored under the judge's ordered criteria, it is weak on scenario
# (commute, not waking) and believability (fed twice en route).
OLD_ENTRY = (
    "Sorry boss, Google Maps rerouted me past my childhood home, "
    "Mom fed me twice, and now I'm two hours late."
)
# scenario, funny, relatable, original, believable
OLD_SCORES = (6, 8, 7, 8, 5)

# (mechanism, text, scenario, funny, relatable, original, believable)
CANDIDATES = [
    ("dream-boss-day-off-praise",
     "Sorry boss, dream-you gave me today off and praised my "
     "punctuality. I believed him. Two hours late—running now, real boss.",
     10, 10, 9, 10, 9),
    ("dream-boss-day-off",
     "Sorry boss, dream-you gave me the day off and I believed him "
     "completely. Real me is two hours late, running.",
     10, 9, 9, 10, 9),
    ("bed-edge-second-wake",
     "Sorry boss, I woke up on time, sat on the bed's edge to think, "
     "and woke up again two hours late.",
     10, 8, 10, 8, 10),
    ("blink-investigation",
     "Sorry boss, I woke at seven, blinked, and it was nine. The "
     "blink is under investigation. Two hours late, running now.",
     10, 9, 9, 9, 8),
    ("dream-meeting-notes",
     "Sorry boss, in my dream I already attended our meeting and took "
     "notes. Woke up two hours late, bringing imaginary notes.",
     10, 9, 8, 9, 8),
    ("dream-commute-worked",
     "Sorry boss, I dreamed I got ready, commuted, and worked an "
     "hour. Woke up in pajamas, two hours late, coming now.",
     10, 8, 10, 7, 9),
    ("weighted-blanket-won",
     "Sorry boss, my weighted blanket won. I negotiated, lost, and "
     "woke two hours late. Running now, still in pajama pants.",
     9, 9, 8, 9, 8),
    ("revenge-scroll-debt",
     "Sorry boss, I revenge-scrolled until 3 a.m. and my body "
     "collected the debt this morning. Two hours late, sorry.",
     10, 8, 10, 7, 9),
    ("calendar-holiday-lie",
     "Sorry boss, my calendar showed a holiday, I celebrated by "
     "sleeping, then reality updated. Two hours late, running now.",
     9, 8, 8, 8, 8),
    ("drilling-white-noise",
     "Sorry boss, the neighbor's 6 a.m. drilling became my white "
     "noise and I slept like a baby. Two hours late.",
     9, 8, 7, 9, 8),
    ("rain-playlist-loop",
     "Sorry boss, my rain-sounds playlist looped all morning and my "
     "brain filed it under 'still night.' Two hours late.",
     9, 7, 8, 8, 9),
    ("sunrise-lamp-sunset",
     "Sorry boss, my sunrise lamp was set to sunset, so my bedroom "
     "voted for evening. Two hours late, running now.",
     9, 8, 7, 9, 7),
    ("phone-ceiling-film",
     "Sorry boss, my phone face-unlocked on my pillow all night and "
     "drained itself filming my ceiling. Two hours late.",
     9, 8, 7, 9, 7),
    ("dog-chest-pin",
     "Sorry boss, my dog slept on my chest like a furry sandbag and "
     "I couldn't legally move. Two hours late.",
     9, 8, 8, 7, 8),
    ("cat-paw-snooze",
     "Sorry boss, my cat learned the snooze button and has been "
     "protecting my sleep professionally. Two hours late, coming.",
     9, 8, 7, 7, 7),
    ("thumb-muscle-memory",
     "Sorry boss, my thumb snoozed in its sleep. I have no memory "
     "of it, only consequences. Two hours late, running.",
     10, 7, 9, 7, 9),
    ("blackout-curtain-noon",
     "Sorry boss, my blackout curtains convinced me it was still "
     "midnight at 9 a.m. Two hours late, sprinting now.",
     10, 7, 8, 7, 9),
    ("vacation-body-clock",
     "Sorry boss, my body is still on vacation time and refused the "
     "return flight. Two hours late, dragging it in now.",
     9, 7, 9, 6, 9),
    ("earplugs-snore-shield",
     "Sorry boss, I wore earplugs against my partner's snoring and "
     "successfully blocked the entire morning. Two hours late.",
     9, 8, 8, 7, 8),
    ("shower-dream-rinse",
     "Sorry boss, I dreamed my whole morning routine, including the "
     "shower. Reality skipped it. Two hours late, coming.",
     10, 7, 8, 7, 8),
    ("coffee-machine-dream",
     "Sorry boss, I dreamed the coffee machine woke me, so I never "
     "set anything real. Two hours late, uncaffeinated.",
     9, 7, 8, 7, 7),
    ("hotel-curtain-home",
     "Sorry boss, I slept like it was a hotel checkout day and "
     "nobody knocked. Two hours late, running now.",
     9, 7, 7, 8, 7),
    ("five-alarms-lullaby",
     "Sorry boss, five alarms went off and my brain remixed them "
     "into a lullaby. Two hours late, sprinting now.",
     10, 7, 9, 5, 9),
    ("woke-checked-time-slept",
     "Sorry boss, I checked the time at seven, felt proud, and "
     "rewarded myself by waking two hours late. Running now.",
     10, 8, 10, 6, 10),
]

MAX_WORDS = 24          # brief: under 25 words
MAX_CHARS = 180         # gate: 1 to 180 characters
BANNED = ("google maps", "mom fed", "childhood home")  # round 2 angle


def total(candidate):
    return sum(candidate[2:])


def word_count(text):
    return len(text.replace("—", " ").split())


def validate():
    assert len(CANDIDATES) >= 20, "need at least 20 candidates"
    mechanisms = [c[0] for c in CANDIDATES]
    assert len(set(mechanisms)) == len(mechanisms), "mechanisms must differ"
    texts = [c[1] for c in CANDIDATES]
    assert len(set(texts)) == len(texts), "texts must differ"
    for mechanism, text, *scores in CANDIDATES:
        assert word_count(text) <= MAX_WORDS, (mechanism, word_count(text))
        assert 1 <= len(text) <= MAX_CHARS, (mechanism, len(text))
        assert "\n" not in text, mechanism
        assert "boss" in text.lower(), mechanism
        assert "two hours late" in text.lower(), mechanism
        lowered = text.lower()
        for banned in BANNED:
            assert banned not in lowered, (mechanism, banned)
        assert len(scores) == 5 and all(0 <= s <= 10 for s in scores)


def pairwise_bracket():
    """Single-elimination bracket seeded by total score.

    Each pairing is decided head-to-head in the judge's criterion
    order: higher total advances; ties break on funny, then
    relatable, then original. Returns (winner, rounds).
    """
    seeded = sorted(CANDIDATES, key=total, reverse=True)
    size = 1
    while size < len(seeded):
        size *= 2
    bracket = seeded + [None] * (size - len(seeded))

    def seed_order(n):
        if n == 1:
            return [1]
        previous = seed_order(n // 2)
        order = []
        for seed in previous:
            order.extend([seed, n + 1 - seed])
        return order

    bracket = [bracket[seed - 1] for seed in seed_order(size)]

    rounds = []
    while len(bracket) > 1:
        winners, log = [], []
        for i in range(0, len(bracket), 2):
            a, b = bracket[i], bracket[i + 1]
            if a is None or b is None:
                winner = a or b
                log.append(f"{winner[0]} advances (bye)")
            else:
                key = lambda c: (total(c), c[3], c[4], c[5])  # noqa: E731
                winner, loser = (a, b) if key(a) >= key(b) else (b, a)
                log.append(
                    f"{winner[0]} ({total(winner)}) beats "
                    f"{loser[0]} ({total(loser)})"
                )
            winners.append(winner)
        rounds.append(log)
        bracket = winners
    return bracket[0], rounds


def head_to_head_vs_old(winner):
    """Pairwise verdict of the winner against the round 2 entry.

    Walks the judge's criteria in order and records where the winner
    leads, ties, or trails, so 'clearly better' is checked criterion
    by criterion rather than only on the total.
    """
    names = ("scenario", "funny", "relatable", "original", "believable")
    verdicts = []
    for name, new, old in zip(names, winner[2:], OLD_SCORES):
        verdicts.append((name, new, old, new - old))
    leads = sum(1 for *_, diff in verdicts if diff > 0)
    trails = sum(1 for *_, diff in verdicts if diff < 0)
    return verdicts, leads, trails


def main():
    validate()
    ranked = sorted(CANDIDATES, key=total, reverse=True)
    winner, rounds = pairwise_bracket()

    # The bracket winner must be the outright top scorer, beat the
    # runner-up, and clear the round 2 entry by a wide margin under
    # the judge's ordered criteria, so the resubmit is clearly better.
    assert winner is ranked[0], "bracket winner is not the top scorer"
    assert total(winner) > total(ranked[1]), "winner must beat runner-up"
    old_total = sum(OLD_SCORES)
    assert total(winner) >= old_total + 10, (
        f"winner {total(winner)} not clearly above old {old_total}"
    )
    assert winner[1] != OLD_ENTRY
    verdicts, leads, trails = head_to_head_vs_old(winner)
    assert leads >= 4 and trails == 0, (verdicts, leads, trails)

    print(f"Candidates: {len(CANDIDATES)} distinct mechanisms")
    print("Top 5 (scenario/funny/relatable/original/believable):")
    for c in ranked[:5]:
        print(f"  {total(c):2d}/50 {c[0]:26s} {c[2:]}  {c[1]}")
    print(f"Old entry:  {old_total}/50 {OLD_SCORES}  {OLD_ENTRY}")
    print("Head-to-head vs old (criterion: new vs old):")
    for name, new, old, diff in verdicts:
        print(f"  {name:11s} {new:2d} vs {old:2d}  ({diff:+d})")
    print(f"  winner leads {leads}/5 criteria, trails {trails}")
    for number, log in enumerate(rounds, 1):
        print(f"Bracket round {number}:")
        for line in log:
            print(f"  {line}")
    print(f"Winner: {winner[0]} {total(winner)}/50 "
          f"({word_count(winner[1])} words, {len(winner[1])} chars)")
    print(winner[1])

    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(winner[1] + "\n")

    # Re-read the written artifact and hold it to the exact gate:
    # UTF-8 text of 1 to 180 characters, not only white space, and
    # under 25 words per the brief.
    with open("/output/entry.txt", encoding="utf-8") as fh:
        written = fh.read()
    assert written.strip() == winner[1]
    assert 1 <= len(written.strip()) <= MAX_CHARS
    assert word_count(written.strip()) <= MAX_WORDS
    print(f"Gate OK: /output/entry.txt {len(written.strip())} chars, "
          f"{word_count(written.strip())} words")


if __name__ == "__main__":
    main()
