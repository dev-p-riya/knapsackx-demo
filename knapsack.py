from colorama import init, Fore, Style
import time
import random

init(autoreset=True)

# ───────────────────────────────────────────────
# Small fixed example (shown first)
# ───────────────────────────────────────────────
print("\n" + Fore.CYAN + "Small (original)" + Style.RESET_ALL)
print("-" * 60)

items = [(60, 10), (100, 20), (120, 30)]
capacity = 50
print(f"Items: {len(items)}, Capacity: {capacity}")

# Greedy (small example)
sorted_items = sorted(items, key=lambda x: x[0]/x[1], reverse=True)
cw = 0; cv = 0; sel = []
for v, w in sorted_items:
    if cw + w <= capacity:
        cw += w
        cv += v
        sel.append((v, w))
greedy_small_val = cv

# DP (small example)
n = len(items)
W = capacity
dp = [[0] * (W + 1) for _ in range(n + 1)]
for i in range(1, n + 1):
    v, w = items[i-1]
    for ww in range(W + 1):
        dp[i][ww] = dp[i-1][ww]
        if w <= ww:
            dp[i][ww] = max(dp[i][ww], dp[i-1][ww - w] + v)
dp_small_val = dp[n][W]

print(f"Optimal value (DP): {dp_small_val}\n")

# ───────────────────────────────────────────────
# Comparison functions
# ───────────────────────────────────────────────

def run_greedy(items_local, cap_local):
    start = time.perf_counter()
    s = sorted(items_local, key=lambda x: x[0]/x[1], reverse=True)
    cw = cv = 0
    for v, w in s:
        if cw + w <= cap_local:
            cw += w
            cv += v
    return cv, time.perf_counter() - start

def run_dp(items_local, cap_local):
    start = time.perf_counter()
    n_local = len(items_local)
    W_local = cap_local
    dp_local = [[0] * (W_local + 1) for _ in range(n_local + 1)]
    for i in range(1, n_local + 1):
        v, w = items_local[i-1]
        for ww in range(W_local + 1):
            dp_local[i][ww] = dp_local[i-1][ww]
            if w <= ww:
                dp_local[i][ww] = max(dp_local[i][ww], dp_local[i-1][ww - w] + v)
    return dp_local[n_local][W_local], time.perf_counter() - start

def run_bb(items_local, cap_local):
    start = time.perf_counter()
    sorted_bb = sorted(enumerate(items_local), key=lambda x: x[1][0]/x[1][1], reverse=True)
    
    def g_bound(rem, start_i):
        if rem <= 0: return 0
        b = 0; c = rem
        for ii in range(start_i, len(sorted_bb)):
            _, (vv, ww) = sorted_bb[ii]
            if ww <= c:
                b += vv; c -= ww
            else:
                b += vv * (c / ww); break
        return b
    
    best_v = 0
    
    def bb_rec(idx, cur_v, cur_w):
        nonlocal best_v
        if idx == len(sorted_bb):
            best_v = max(best_v, cur_v)
            return
        rem = cap_local - cur_w
        if cur_v + g_bound(rem, idx) <= best_v:
            return
        bb_rec(idx + 1, cur_v, cur_w)
        o_idx, (vv, ww) = sorted_bb[idx]
        if cur_w + ww <= cap_local:
            bb_rec(idx + 1, cur_v + vv, cur_w + ww)
    
    bb_rec(0, 0, 0)
    return best_v, time.perf_counter() - start

# ───────────────────────────────────────────────
# Test cases & nice table
# ───────────────────────────────────────────────

test_cases = [
    {"name": "Small (original)", "n": 3, "capacity": 50},
    {"name": "Medium - 15 items", "n": 15, "capacity": 150},
    {"name": "Larger - 30 items", "n": 30, "capacity": 400},
]

print("\n" + Fore.YELLOW + "FINAL COMPARISON + TIMING" + Style.RESET_ALL)
print("=" * 70)

for case in test_cases:
    print(f"\n{Fore.CYAN}{case['name']}{Style.RESET_ALL}")
    print("-" * 70)
    
    random.seed(42)
    items_local = [(random.randint(10, 200), random.randint(5, 80)) for _ in range(case["n"])]
    cap_local = case["capacity"]
    
    print(f"Items: {len(items_local):2d}    Capacity: {cap_local:3d}\n")
    
    g_val, g_time = run_greedy(items_local, cap_local)
    d_val, d_time = run_dp(items_local, cap_local)
    b_val, b_time = run_bb(items_local, cap_local)
    
    # ── Table ──────────────────────────────────────────────────────────────
    header = f"{'Method':<20} | {'Value':^10} | {'Time (s)':^12} | {'Optimal?':^10}"
    print(Fore.CYAN + header + Style.RESET_ALL)
    print(Fore.WHITE + "-" * 70 + Style.RESET_ALL)
    
    def row(method, value, time_s, is_optimal):
        color_v = Fore.GREEN if is_optimal else Fore.YELLOW
        color_t = Fore.MAGENTA
        opt_text = f"{Fore.GREEN}Yes{Style.RESET_ALL}" if is_optimal else f"{Fore.RED}No{Style.RESET_ALL}"
        return (f"{Fore.BLUE}{method:<20}{Style.RESET_ALL} | "
                f"{color_v}{value:^10}{Style.RESET_ALL} | "
                f"{color_t}{time_s:>10.6f}{Style.RESET_ALL} | "
                f"{opt_text:^10}")
    
    print(row("Greedy", g_val, g_time, g_val == d_val))
    print(row("DP", d_val, d_time, True))
    print(row("Branch & Bound", b_val, b_time, True))
    print("-" * 70)