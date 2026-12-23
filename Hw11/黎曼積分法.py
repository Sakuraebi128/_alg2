import itertools
import time

def integral(f, low, high, max_total_points=200000):
    """
    黎曼積分法計算 n 變數積分 (中點法則)
    若 m^n 超過執行上限，會提出維度災難警告並中止。
    """
    n = len(low)
    
    # 根據維度自動決定每個維度要切幾等分 (m)
    m = max(2, int(max_total_points ** (1 / n)))
    total_points = m ** n
    
    if total_points > max_total_points:
        print(f"[跳過計算] 維度 n={n}，即使每維只切 {m} 份，總計算量高達 {total_points:.2e} 次 (維度災難)！")
        return None
        
    dx_list = [(high[i] - low[i]) / m for i in range(n)]
    dv = 1.0
    for dx in dx_list:
        dv *= dx
        
    axes = [
        [low[i] + (k + 0.5) * dx_list[i] for k in range(m)]
        for i in range(n)
    ]
    
    total = 0.0
    for pt in itertools.product(*axes):
        total += f(pt)
        
    return total * dv

# --- 測試範例 ---
if __name__ == "__main__":
    f = lambda x: sum(xi**2 for xi in x)
    print("=== 5. 黎曼積分法測試 (1D, 2D, 5D, 100D) ===")
    
    for n in [1, 2, 5, 100]:
        low = [0.0] * n
        high = [1.0] * n
        t0 = time.time()
        ans = integral(f, low, high)
        dt = time.time() - t0
        
        exact = n / 3
        if ans is not None:
            print(f"n={n:3d} | 黎曼積分: {ans:8.4f} | 解析解: {exact:8.4f} | 誤差: {abs(ans-exact):.4f} | 耗時: {dt:.4f}s")
