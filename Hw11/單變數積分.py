import random

def integral_1d_mc(f, low, high, samples=100000):
    """單變數蒙地卡羅積分"""
    total = 0.0
    for _ in range(samples):
        x = random.uniform(low, high)
        total += f(x)
    return (high - low) * (total / samples)

# --- 測試範例 ---
if __name__ == "__main__":
    f = lambda x: x**2
    mc_val = integral_1d_mc(f, 0, 1, samples=100000)
    
    print("=== 2. 單變數蒙地卡羅積分 ===")
    print(f"∫[0,1] x^2 dx 蒙地卡羅解: {mc_val:.6f} (解析解: {1/3:.6f})\n")
