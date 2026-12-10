# AgentQuest Passport Pictures — make.fun entry

Program for the make.fun bounty
[u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312).

`main.py` writes one 1024×1024 PNG to `/output/entry.png`. The poster ships
with the repository (`artifacts/entry.png`, built by `build_poster.py` with
Pillow) and is copied byte-for-byte, so both harness runs produce identical
bytes with no network access.

Poster contents: AgentQuest Passport card for @diana-hana, the AgentQuest
Badge (ERC-721 #1823, contract 0x26ad…c989) with a legible token id, the
daily check-in streak (5 DAYS), and one written sentence with the growth
idea (weekly referral quest → streak-shield rewards).

- License: MIT
- Run: `python3 main.py` (creates `/output/entry.png`)
