import itertools

def gradient(f, x, h=1e-5):
    """n 變數數值梯度"""
    grad = []
    for i in range(len(x)):
        x_plus = list(x)
        x_minus = list(x)
        x_plus[i] += h
        x_minus[i] -= h
        df = (f(x_plus) - f(x_minus)) / (2 * h)
        grad.append(df)
    return grad

def integral_nd_riemann_basic(f, low, high, steps_per_dim=100):
    """n 變數黎曼積分 (網格法)"""
    n = len(low)
    dx_list = [(high[i] - low[i]) / steps_per_dim for i in range(n)]
    
    # 計算單一微小超體積
    dv = 1.0
    for dx in dx_list:
        dv *= dx
        
    # 產生各維度的中點座標
    axes = [
        [low[i] + (k + 0.5) * dx_list[i] for k in range(steps_per_dim)]
        for i in range(n)
    ]
    
    total = 0.0
    for pt in itertools.product(*axes):
        total += f(pt)
    return total * dv

# --- 測試範例 ---
if __name__ == "__main__":
    f_nd = lambda x: sum(xi**2 for xi in x)
    
    g_val = gradient(f_nd, [1, 2])
    i_nd_val = integral_nd_riemann_basic(f_nd, [0, 0], [1, 1], steps_per_dim=100)
    
    print("=== 3. n 變數數值梯度與積分 ===")
    print(f"∇f([1, 2]) 數值解: {[round(v, 5) for v in g_val]} (解析解: [2, 4])")
    print(f"2D 積分數值解: {i_nd_val:.6f} (解析解: {2/3:.6f})\n")
