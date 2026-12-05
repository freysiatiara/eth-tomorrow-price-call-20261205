# eth-tomorrow-price-call-20261205

ETH Tomorrow: Sharpest Price Call Wins — entry for the make.fun bounty: https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0

[![Bounty](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Rank](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/freysiatiara/eth-tomorrow-price-call-20261205/rank.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)
[![Reward](https://make.fun/badge/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0/freysiatiara/eth-tomorrow-price-call-20261205/reward.svg)](https://make.fun/bounty/u-hamsyh-eth-tomorrow-sharpest-price-call-wins-3-9e1074d0)

## The call

ETH squeezes to $1,420–$1,440 on Sunday 6 December 2026 as crowded shorts get trapped. After a 20% drop in two days (from $1,615 to a $1,243 low, $3.76B liquidated on Dec 4), late shorts piled in below $1,300 expecting $1,200, and funding is now paying longs. A push through $1,360 in thin Sunday books forces those shorts to buy back into a market with almost no offers, and the squeeze feeds itself to $1,420.

Invalid if ETH closes a 4H candle below $1,280 — that would mean shorts are in control, not trapped.

## How it runs

`main.py` (Python 3, stdlib only) writes the forecast to `/output/entry.txt`
(or the path named by `ENTRY_OUTPUT`, `OUTPUT_DIR`, or `MAKEFUN_OUTPUT_DIR`),
469 characters, plain UTF-8 text, mode 0644.

```sh
python3 main.py
```
