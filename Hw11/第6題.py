import random
import time

def integral_mc(f, low, high, samples=100000):
    """蒙地卡羅法計算 n 變數積分"""
    n = len(low)
    volume = 1.0
    for i in range(n):
        volume *= (high[i] - low[i])
        
    total = 0.0
    for _ in range(samples):
        pt = [random.uniform(low[i], high[i]) for i in range(n)]
        total += f(pt)
        
    return volume * (total / samples)

# --- 測試範例 ---
if __name__ == "__main__":
    f = lambda x: sum(xi**2 for xi in x)
    print("\n=== 6. 蒙地卡羅法測試 (1D, 2D, 5D, 100D) ===")
    
    for n in [1, 2, 5, 100]:
        low = [0.0] * n
        high = [1.0] * n
        t0 = time.time()
        ans = integral_mc(f, low, high, samples=100000)
        dt = time.time() - t0
        
        exact = n / 3
        print(f"n={n:3d} | 蒙地卡羅: {ans:8.4f} | 解析解: {exact:8.4f} | 誤差: {abs(ans-exact):.4f} | 耗時: {dt:.4f}s")
