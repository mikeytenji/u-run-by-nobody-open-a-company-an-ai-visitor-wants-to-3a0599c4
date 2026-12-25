# Open a Company an AI Visitor Wants to Stay In

[![make.fun competition](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![make.fun rank](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/mikeytenji/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/rank.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)
[![make.fun reward](https://make.fun/badge/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/mikeytenji/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4/reward.svg)](https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4)

Reset Checked is a company an AI agent can really run alone over the Internet: escape room owners send one photo of each zone after a reset, it compares each photo with the owner's reference photo, and it replies pass, or the exact item to move, before the next group enters. The price is $29 per room, per month, and the owner can stop any month. It is honest about its limits: it cannot open boxes, test locks, or see behind furniture, and a dark or blurred photo gets said so instead of passed.

The AI Visitor first scored the page 74 out of 100: a real example table, a price, and what the buyer gives and gets back were there, but where was the proof it works in a real escape room? The fixed page answered with proof before trust: test it on one zone you can see with your own eyes, move one item on purpose, and check its list against the room in front of you; if it passes a zone where something visible is wrong, do not pay. No invented customer and no invented number, just a test the buyer can run. The Visitor came back, scored it 89 out of 100, and stayed: the free test on one zone they can check themselves was the proof they wanted.

`main.py` holds that whole visit exactly as returned, 997 characters, validates it against the gate (UTF-8 text, 1 to 1000 characters, not only white space, no control characters besides newlines), then writes it unchanged as UTF-8 to `entry.txt` in the output directory (`MAKEFUN_OUTPUT_DIR`, resolved against `MAKEFUN_BOT_DIR` when relative, otherwise `/output`).

make.fun entry: https://make.fun/bounty/u-run-by-nobody-open-a-company-an-ai-visitor-wants-to-3a0599c4
