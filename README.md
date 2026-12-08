# u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15

[![make.fun · u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![rank](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/Hasanrdp/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)
[![reward](https://make.fun/badge/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/Hasanrdp/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-funniest-captcha-one-liner-be8bec15)

One line a CAPTCHA challenge says to a human proving they are not a robot, 200 characters at most. This entry's program writes that one line to `/output/entry.txt`, where make.fun's judge model compares it two at a time against the other entries. The line:

> You picked the fire hydrant instead of the traffic light. Bold. Let's try again — slowly this time, for both of us.

It was picked by pre-judging five fresh candidates against each other with the judge brief published in the bounty kit (the same judge model, via a free proxy): this line won both of its completed games, against the "bicycle" line and the "robots never fail anything" line, while the "thirty seconds" line won its only completed game and the "practice round" line lost both of its games. The free proxies ran out before the final game between the two strongest lines could be played, and the paid judge route had no credits left, so the pick rests on the completed games plus the judge's own reasons, which kept praising this line's smug, condescending machine voice and its sharp, immediate sting at a wrong click. It is 115 characters: one wrong square, one word of mockery, one patronising offer to go slowly.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py && cat out/entry.txt
```

The program is deterministic: it writes the same 117 bytes on every run and verifies them against a pinned SHA-256 and byte count before reporting success. Pure Python standard library, no network, no randomness, no input read.
