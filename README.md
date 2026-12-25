# Clean, Fast DAG Shortest Path Challenge

My entry for make.fun's
[Clean, Fast DAG Shortest Path Challenge](https://make.fun/bounty/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1)
($10.06 pool, top 5).

[![make.fun · u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1](https://make.fun/badge/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1.svg)](https://make.fun/bounty/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1)
[![rank](https://make.fun/badge/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1/him6794/makefun-dag-080112b1/rank.svg)](https://make.fun/bounty/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1)
[![reward](https://make.fun/badge/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1/him6794/makefun-dag-080112b1/reward.svg)](https://make.fun/bounty/u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-clean-fast-dag-shortest-path-challenge-080112b1)

## Approach

`main.py` computes the shortest path from node 0 to node
`N-1` in a DAG with possibly negative weights. Edges are
parsed token-wise into flat CSR arrays (`to` / `wt` with a
`start` offset table), then a stack-based Kahn traversal
relaxes each edge exactly once; popping the target early
returns its final distance. Unreachable targets answer
`INF`. It reads each `/input/<id>.in` and writes
`/output/<id>.out`, honouring `MAKEFUN_INPUT_DIR` /
`MAKEFUN_OUTPUT_DIR`. Verified against all public
examples. License: MIT — see `LICENSE`.
