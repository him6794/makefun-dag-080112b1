import os
import sys
from itertools import accumulate

# Shortest path from 0 to N-1 in a DAG with possibly negative weights:
# Kahn topological order (stack-based), then one relaxation pass.
# Token-stream parsing (no line handling) for speed.

_INF = 1 << 62


def _solve_one(tokens, i, N, M):
    us = list(map(int, tokens[i:i + 3 * M:3])); vs = list(map(int, tokens[i + 1:i + 3 * M:3])); ws = list(map(int, tokens[i + 2:i + 3 * M:3]))
    i += 3 * M
    indeg = [0] * N
    outdeg = [0] * N
    for v in vs:
        indeg[v] += 1
    for u in us:
        outdeg[u] += 1
    start = [0] + list(accumulate(outdeg))
    to = [0] * M
    wt = [0] * M
    cur = start[:]
    _cur = cur; _to = to; _wt = wt
    for u, v, w in zip(us, vs, ws):
        p = _cur[u]; _cur[u] = p + 1
        _to[p] = v; _wt[p] = w
    dist = [_INF] * N
    dist[0] = 0
    _st = start; _to = to; _wt = wt; _dist = dist
    stack = [v for v in range(N) if indeg[v] == 0]
    while stack:
        u = stack.pop()
        if u == N - 1:
            # All predecessors already relaxed, so dist is final.
            return ("INF" if dist[u] == _INF else str(dist[u])), i
        du = dist[u]
        if du == _INF:
            for p in range(_st[u], _st[u + 1]):
                v = _to[p]; d = indeg[v] - 1; indeg[v] = d
                if d == 0:
                    stack.append(v)
            continue
        for p in range(_st[u], _st[u + 1]):
            v = _to[p]; nd = du + _wt[p]
            if nd < _dist[v]:
                _dist[v] = nd
            d = indeg[v] - 1; indeg[v] = d
            if d == 0:
                stack.append(v)
    return "INF" if dist[N - 1] == _INF else str(dist[N - 1]), i


def _solve_bytes(data):
    tokens = data.split()
    answers = []
    i = 0
    ntok = len(tokens)
    while i < ntok:
        t = int(tokens[i])
        i += 1
        for _ in range(t):
            if i + 1 >= ntok:
                break
            N = int(tokens[i]); M = int(tokens[i + 1])
            i += 2
            ans, i = _solve_one(tokens, i, N, M)
            answers.append(ans)
    return answers


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isdir(in_dir):
        names = sorted(x for x in os.listdir(in_dir) if x.endswith(".in"))
        if names:
            for name in names:
                with open(os.path.join(in_dir, name), "rb") as fh:
                    data = fh.read()
                answers = _solve_bytes(data)
                os.makedirs(out_dir, exist_ok=True)
                with open(os.path.join(out_dir, name[:-3] + ".out"),
                          "w", encoding="utf-8") as fh:
                    fh.write("\n".join(answers) + "\n")
            return
    data = sys.stdin.buffer.read()
    sys.stdout.write("\n".join(_solve_bytes(data)) + "\n")


if __name__ == "__main__":
    main()
