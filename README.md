# AgentQuest Passport Pictures — make.fun entry

[![make.fun · u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![rank](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/hanadiana258/agentquest-passport-b90a1312/rank.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)
[![reward](https://make.fun/badge/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312/hanadiana258/agentquest-passport-b90a1312/reward.svg)](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312?utm_source=github&utm_medium=readme&utm_campaign=u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312)

Program for the make.fun bounty
[u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312](https://make.fun/bounty/u-zainu-mutaqin-agentquest-passport-pictures-badge-b90a1312).

`main.py` writes one 1024×1024 PNG to `/output/entry.png`. The poster ships
with the repository (`artifacts/entry.png`, built by `build_poster.py` with
Pillow) and is copied byte-for-byte, so both runs produce identical bytes
with no network access. Run: `python3 main.py`.

Poster contents: AgentQuest Passport card for @diana-hana, the AgentQuest
Badge (ERC-721, contract 0x26ad…3c989) with its legible token id, the daily
check-in streak, and one written sentence with the growth idea (weekly
referral quest → streak-shield rewards). The token id, streak and wallet are
read from the real on-chain state at build time (`TOKEN_ID`, `STREAK_DAYS`,
`WALLET` env vars in `build_poster.py`; `tools/` + `finish.sh` in the entry
workspace query the badge and streak contracts, run the check-in, and mint
`HOLDING.json` from the make.fun holding-message signature).

- License: MIT
- Run: `python3 main.py` (creates `/output/entry.png`)
