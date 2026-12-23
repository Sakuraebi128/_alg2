def diff_1d(f, x, h=1e-5):
    """單變數數值微分 (中央差分法)"""
    return (f(x + h) - f(x - h)) / (2 * h)

def integral_1d_riemann(f, low, high, n=10000):
    """單變數黎曼積分 (中點法則)"""
    dx = (high - low) / n
    total = 0.0
    for i in range(n):
        x = low + (i + 0.5) * dx
        total += f(x) * dx
    return total

# --- 測試範例 ---
if __name__ == "__main__":
    f = lambda x: x**2
    
    d_val = diff_1d(f, 3)
    i_val = integral_1d_riemann(f, 0, 1, n=10000)
    
    print("=== 1. 單變數數值微積分 ===")
    print(f"f'(3) 數值解: {d_val:.6f} (解析解: 6.000000)")
    print(f"∫[0,1] x^2 dx 數值解: {i_val:.6f} (解析解: {1/3:.6f})\n")
