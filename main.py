"""Shortest Path Blitz: fastest single-source shortest path solver.

Reads the single case file from /input/<id>.in and writes one answer per
query to /output/<id>.out. Exact Python integers throughout (path totals
can pass 2**53), non-negative weights, Dijkstra with heapq, one run per
distinct query source, early exit once every target of a source is settled.
"""

import os

from heapq import heappush, heappop

INF = 1 << 62


def main():
    # The harness names the mounts in the environment (MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR); under the docker driver those are /input and
    # /output, under the local process driver they are host directories.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    in_name = None
    for fname in os.listdir(in_dir):
        if fname.endswith(".in"):
            in_name = fname
            break
    if in_name is None:  # fall back to whatever single file is there
        in_name = os.listdir(in_dir)[0]
    case_id = in_name[:-3] if in_name.endswith(".in") else in_name
    with open(os.path.join(in_dir, in_name), "rb") as fh:
        data = fh.read()

    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]

    adj = [[] for _ in range(n)]
    idx = 3
    for _ in range(m):
        u = nums[idx]
        v = nums[idx + 1]
        w = nums[idx + 2]
        idx += 3
        adj[u].append((v, w))

    ans = ["-1"] * q
    # Group queries by source; within a source, by target (dedupes repeats).
    by_src = {}
    for qi in range(q):
        s = nums[idx]
        t = nums[idx + 1]
        idx += 2
        if s == t:
            ans[qi] = "0"
        else:
            tgt = by_src.get(s)
            if tgt is None:
                by_src[s] = {t: [qi]}
            elif t in tgt:
                tgt[t].append(qi)
            else:
                tgt[t] = [qi]

    if by_src:
        # Stamp arrays avoid an O(N) dist reset per source: a node is only
        # touched when its stamp equals the current run id. The done stamp
        # also stops a node pushed twice at the same distance from being
        # expanded twice (zero-weight edges make that common).
        dist = [0] * n
        stamp = [0] * n
        done = [0] * n
        run = 0
        push = heappush
        pop = heappop
        for src, targets in by_src.items():
            run += 1
            stamp[src] = run
            dist[src] = 0
            heap = [(0, src)]
            pending = set(targets)
            while heap:
                d, u = pop(heap)
                if stamp[u] != run or d != dist[u] or done[u] == run:
                    continue
                done[u] = run
                if u in pending:
                    pending.discard(u)
                    ds = str(d)
                    for qi in targets[u]:
                        ans[qi] = ds
                    if not pending:
                        break
                for v, w in adj[u]:
                    nd = d + w
                    if stamp[v] != run or nd < dist[v]:
                        stamp[v] = run
                        dist[v] = nd
                        push(heap, (nd, v))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, case_id + ".out"), "wb") as fh:
        fh.write(("\n".join(ans) + "\n").encode())


if __name__ == "__main__":
    main()
