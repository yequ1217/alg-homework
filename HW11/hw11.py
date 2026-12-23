import math
import random


def derivative(f, x, h=1e-7):
    return (f(x + h) - f(x - h)) / (2 * h)


def integral_1d(f, a, b, n=100000):
    h = (b - a) / n
    s = 0.5 * (f(a) + f(b))
    for i in range(1, n):
        s += f(a + i * h)
    return s * h


def monte_carlo_circle(r=1.0, n=200000, seed=0):
    rng = random.Random(seed)
    inside = 0
    points = []
    for _ in range(n):
        x = rng.uniform(-r, r)
        y = rng.uniform(-r, r)
        ok = x * x + y * y <= r * r
        if ok:
            inside += 1
        if len(points) < 5000:
            points.append((x, y, ok))
    area = (2 * r) * (2 * r) * inside / n
    return area, points


def plot_circle(points, r=1.0, width=41, height=21):
    grid = [[" " for _ in range(width)] for _ in range(height)]
    for x, y, ok in points:
        col = int((x + r) / (2 * r) * (width - 1))
        row = int((r - y) / (2 * r) * (height - 1))
        if 0 <= row < height and 0 <= col < width:
            grid[row][col] = "." if ok else "x"
    return "\n".join("".join(row) for row in grid)


def gradient(f, x, h=1e-6):
    g = []
    for i in range(len(x)):
        x1 = list(x)
        x2 = list(x)
        x1[i] += h
        x2[i] -= h
        g.append((f(x1) - f(x2)) / (2 * h))
    return g


def riemann_nd(f, low, high, n_per_dim):
    dims = len(low)
    total = 1
    for _ in range(dims):
        total *= n_per_dim
    widths = [(high[i] - low[i]) / n_per_dim for i in range(dims)]
    volume = 1.0
    for w in widths:
        volume *= w
    s = 0.0
    for idx in range(total):
        x = []
        t = idx
        for d in range(dims):
            j = t % n_per_dim
            t //= n_per_dim
            x.append(low[d] + (j + 0.5) * widths[d])
        s += f(x)
    return s * volume


def monte_carlo_nd(f, low, high, n=200000, seed=0):
    rng = random.Random(seed)
    dims = len(low)
    box = 1.0
    for i in range(dims):
        box *= (high[i] - low[i])
    s = 0.0
    for _ in range(n):
        x = [rng.uniform(low[i], high[i]) for i in range(dims)]
        s += f(x)
    return box * s / n


def monte_carlo_hypersphere_volume(dim, r=1.0, n=300000, seed=0):
    rng = random.Random(seed)
    inside = 0
    for _ in range(n):
        s = 0.0
        for _ in range(dim):
            v = rng.uniform(-r, r)
            s += v * v
            if s > r * r:
                break
        else:
            pass
        if s <= r * r:
            inside += 1
    return ((2 * r) ** dim) * inside / n


def demo():
    print("1) 單變數數值微分/積分")
    f = lambda x: x ** 2
    print("f(x)=x^2, f'(2) ~", derivative(f, 2))
    print("∫_0^1 x^2 dx ~", integral_1d(f, 0, 1))

    print("\n2) 蒙地卡羅圓面積")
    area, points = monte_carlo_circle(r=1.0, n=100000, seed=1)
    print("估計面積 ~", area, " 真實 pi ~", math.pi)
    print(plot_circle(points))

    print("\n3) n 變數數值微分(梯度)/積分")
    g = lambda x: x[0] ** 2 + 3 * x[1] ** 2 + x[0] * x[1]
    print("g(x,y)=x^2+3y^2+xy, grad at (1,2) ~", gradient(g, [1.0, 2.0]))
    print("∫∫_(0..1)x^2+y^2 dxdy ~", riemann_nd(lambda x: x[0] ** 2 + x[1] ** 2, [0, 0], [1, 1], 200))

    print("\n4) 蒙地卡羅 n 維超球體積")
    for dim in [2, 3, 5]:
        est = monte_carlo_hypersphere_volume(dim, 1.0, n=200000, seed=2)
        print(f"dim={dim} volume~{est}")

    print("\n5) 黎曼積分法 integral(f, low, high)")
    fsum = lambda x: sum(v * v for v in x)
    for dims, n_per_dim in [(1, 200000), (2, 400), (5, 12)]:
        low = [0.0] * dims
        high = [1.0] * dims
        est = riemann_nd(fsum, low, high, n_per_dim)
        print(f"dims={dims}, n_per_dim={n_per_dim}, integral~{est}, exact~{dims/3}")
    print("dims=100 黎曼積分不可行（網格點數會爆炸），改用蒙地卡羅估計")

    print("\n6) 蒙地卡羅 n 變數積分")
    for dims, n in [(1, 200000), (2, 200000), (5, 200000), (100, 200000)]:
        low = [0.0] * dims
        high = [1.0] * dims
        est = monte_carlo_nd(fsum, low, high, n=n, seed=3)
        print(f"dims={dims}, monte_carlo~{est}, exact~{dims/3}")


if __name__ == "__main__":
    demo()
