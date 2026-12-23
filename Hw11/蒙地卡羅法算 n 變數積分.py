import random

def integral_nd_mc_basic(f, low, high, samples=100000):
    """n 變數蒙地卡羅積分"""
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
    f_nd = lambda x: sum(xi**2 for xi in x)
    mc_3d = integral_nd_mc_basic(f_nd, [0, 0, 0], [1, 1, 1], samples=100000)
    
    print("=== 4. n 變數蒙地卡羅積分 ===")
    print(f"3D 積分蒙地卡羅解: {mc_3d:.6f} (解析解: 1.000000)\n")
