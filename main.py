"""
Your Instant Noodles' One-Line Yelp Review of Your Life Choices

Gate: write /output/entry.txt containing exactly ONE line, max 199 chars:
a Yelp-style review spoken by a single pack of instant noodles rating the
person who keeps boiling it at 2am instead of going to bed. Strongest lines
fold a star rating into the complaint, pull specific detail from that night
(third packet this week, unwashed mug, assignment due at nine), and land a
turn, not a whine. Judged on noodle's-eye voice, specificity, wit, and a
clean landing.

Draft candidates, each critiqued against: on-brief voice / specificity /
one clean turn landing on first read / quotable.

1. "One star. You only call me at 2am when your life is falling apart."
   Voice is there, but no night-specific detail and the turn is a stock
   late-night-booty-call gag; lands flat, not quotable.
2. "★★★★★ Great customer, boils me perfectly every time, would die again."
   Cute inversion, but it praises instead of rating the life choices, and
   there is nothing specific to this night or this person.
3. "★★☆☆☆ Third packet this week and you still eat me standing over the
   sink like the chair personally offended you."
   Specific and visual, but the sink/chair beat drifts from the 2am and
   go-to-bed brief, and the landing is a shrug rather than a turn.
4. "★★☆☆☆ Boiled at 2:07am in the unwashed mug again — sir, this is a
   kitchen, not a cry for help."
   Strong detail and a clean punch, but 'cry for help' is a familiar
   phrase and the review never says what the night was actually for.
5. "★☆☆☆☆ He said 'just one quick packet' at 2am. Reader, the essay due
   at nine is still 214 words."
   The 214-words detail is excellent and specific; the 'Reader,' framing
   reads more like a tweet than a Yelp review, slightly off-voice.
6. "★★☆☆☆ Third packet this week, boiled at 2:07am in the same unwashed
   mug while your essay due at nine sits at 214 words — I was meant to be
   emergency food, not your personality."
   Star rating up front, three concrete details stacked fast (third
   packet, unwashed mug, 214-word essay), and the final clause turns the
   complaint into a verdict on the person. Quotable on first read.
7. "★★★☆☆ Points for adding an egg this time. Points off for crying into
   the broth and calling it 'extra seasoning'."
   Funny and specific, but the egg/crying beats soften the rating of the
   life choices into two smaller jokes instead of one clean turn.
8. "★☆☆☆☆ Would not recommend being eaten by a man who Googles 'can you
   survive on noodles' while eating noodles."
   A neat loop, but it is a generic noodle joke any pack could say; no
   2am, no tonight, no this-person specificity.
"""

# Winner: candidate 6. It is the only draft that does all four jobs in one
# breath — Yelp stars, noodle's-eye voice, three details only tonight could
# supply, and a final turn ("not your personality") that rates the life
# choices rather than just whining about being boiled.
import os

LINE = (
    "★★☆☆☆ Third packet this week, boiled at 2:07am in the same unwashed "
    "mug while your essay due at nine sits at 214 words — I was meant to "
    "be emergency food, not your personality."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
