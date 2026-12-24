import os
import sys
sys.setrecursionlimit(10000)


def solve_one(U, masks_in):
    full = (1 << U) - 1
    union = 0
    for m in masks_in:
        union |= m
    if union != full:
        return -1
    # dedupe, drop empty, drop dominated (subset of another)
    masks = list({m for m in masks_in if m})
    masks.sort(key=lambda m: -m.bit_count())
    kept = []
    for m in masks:
        if not any(m & ~k == 0 for k in kept):
            kept.append(m)
    masks = kept
    if full in masks:
        return 1
    elem_sets = [[] for _ in range(U)]
    for i, m in enumerate(masks):
        mm = m
        while mm:
            b = mm & -mm
            elem_sets[b.bit_length() - 1].append(i)
            mm ^= b
    elem_union = []
    for lst in elem_sets:
        u = 0
        for i in lst:
            u |= masks[i]
        elem_union.append(u)
    sizes = sorted((m.bit_count() for m in masks), reverse=True)
    pref = [0]
    for s in sizes:
        pref.append(pref[-1] + s)

    def packing_lb(uncovered):
        cnt = 0
        avail = uncovered
        while avail:
            b = avail & -avail
            cnt += 1
            avail &= ~elem_union[b.bit_length() - 1]
        return cnt

    # greedy upper bound
    uncovered = full
    ub = 0
    while uncovered:
        bg = -1
        bm = 0
        for m in masks:
            g = (m & uncovered).bit_count()
            if g > bg:
                bg = g
                bm = m
        uncovered &= ~bm
        ub += 1
    lb = 0
    while pref[lb] < U:
        lb += 1
    lb = max(lb, packing_lb(full))
    if lb >= ub:
        return ub

    failed = {}

    def dfs(uncovered, k):
        if uncovered == 0:
            return True
        if k == 0:
            return False
        prev = failed.get(uncovered)
        if prev is not None and prev >= k:
            return False
        pop = uncovered.bit_count()
        if pref[k] < pop:
            failed[uncovered] = k
            return False
        gains = [(m & uncovered).bit_count() for m in masks]
        if sum(sorted(gains, reverse=True)[:k]) < pop:
            failed[uncovered] = k
            return False
        if packing_lb(uncovered) > k:
            failed[uncovered] = k
            return False
        # branch on uncovered element with fewest covering sets;
        # tie-break: smallest union of covering sets within uncovered
        best_e = -1
        best_key = None
        mm = uncovered
        while mm:
            b = mm & -mm
            e = b.bit_length() - 1
            key = (len(elem_sets[e]), (elem_union[e] & uncovered).bit_count())
            if best_key is None or key < best_key:
                best_key = key
                best_e = e
                if key[0] == 1:
                    break
            mm ^= b
        cand_idx = sorted(elem_sets[best_e], key=lambda i: -gains[i])
        kept_c = []
        for i in cand_idx:
            c = masks[i] & uncovered
            if not any(c & ~o == 0 for o in kept_c):
                kept_c.append(c)
        for c in kept_c:
            if dfs(uncovered & ~c, k - 1):
                return True
        if failed.get(uncovered, -1) < k:
            failed[uncovered] = k
        return False

    for k in range(lb, ub):
        if dfs(full, k):
            return k
    return ub


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    nums = list(map(int, data.split()))
    pos = 1
    t = nums[0]
    out = []
    for _ in range(t):
        U = nums[pos]
        M = nums[pos + 1]
        pos += 2
        masks = []
        for _ in range(M):
            k = nums[pos]
            pos += 1
            m = 0
            for j in range(k):
                m |= 1 << nums[pos + j]
            pos += k
            masks.append(m)
        out.append(str(solve_one(U, masks)))
    os.makedirs(out_dir, exist_ok=True)
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    with open(os.path.join(out_dir, out_name), "w") as f:
        f.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
