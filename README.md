# Santal 33-inspired DIY perfume entry

This repository contains a small Python 3.13 program that writes the selected
beginner perfume recipe as one text file. It uses only the Python standard
library and does not use the network.

## Run

From the repository root, choose an output directory and run:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`OUTPUT_DIR=out python3 main.py` is also accepted when
`MAKEFUN_OUTPUT_DIR` is unset. If neither variable is set, the program uses
`/output`. The selected directory is created automatically.

The program writes `out/entry.txt` (or `entry.txt` in the selected
directory). The file contains the recipe encoded as UTF-8, with no trailing
newline or other added bytes. The character count is printed to standard
error; the entry itself is not printed.

## License

MIT; see `LICENSE`.

[![make.fun · u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
[![rank](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/AARenor/mf_u_jackxyz72_santal_33_at_the_k_2_0756/rank.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/leaderboard)
[![reward](https://make.fun/badge/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce/AARenor/mf_u_jackxyz72_santal_33_at_the_k_2_0756/reward.svg)](https://make.fun/bounty/u-jackxyz72-santal-33-at-the-kitchen-table-a-beginner-e9e311ce)
