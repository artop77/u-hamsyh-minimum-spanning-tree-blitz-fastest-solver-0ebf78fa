import os

def main():
    # In the grader's containers the mounts are /input and /output; the
    # process driver hands the same directories via env vars instead.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    inp = os.listdir(in_dir)[0]
    with open(in_dir + "/" + inp, "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    out_name = inp[:-3] + ".out" if inp.endswith(".in") else inp + ".out"
    if n == 1:
        with open(out_dir + "/" + out_name, "w") as f:
            f.write("0\n")
        return
    edges = []
    ap = edges.append
    # step through the flat int list 3 at a time; skip self-loops at parse
    for idx in range(2, 2 + 3 * m, 3):
        u = nums[idx]; v = nums[idx + 1]
        if u != v:
            ap((nums[idx + 2], u, v))
    edges.sort()
    parent = list(range(n))
    size = [1] * n
    par = parent
    sz = size
    total = 0
    taken = 0
    need = n - 1
    for w, u, v in edges:
        # inline find with path halving (no function-call overhead)
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        rv = v
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    with open(out_dir + "/" + out_name, "wb") as f:
        f.write(str(ans).encode() + b"\n")

main()
