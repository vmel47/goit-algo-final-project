import math
import matplotlib.pyplot as plt


def rotate(vx, vy, ang_rad):
    ca, sa = math.cos(ang_rad), math.sin(ang_rad)
    return vx * ca - vy * sa, vx * sa + vy * ca


def square_points(x, y, ux, uy):
    px, py = -uy, ux

    p0 = (x, y)
    p1 = (x + ux, y + uy)
    p2 = (p1[0] + px, p1[1] + py)
    p3 = (x + px, y + py)
    return [p0, p1, p2, p3]


def draw_pythagoras(ax, x, y, ux, uy, depth, alpha_deg=45):
    if depth <= 0:
        return

    pts = square_points(x, y, ux, uy)
    xs = [p[0] for p in pts] + [pts[0][0]]
    ys = [p[1] for p in pts] + [pts[0][1]]
    ax.plot(xs, ys, linewidth=1)

    p3 = pts[3]

    alpha = math.radians(alpha_deg)

    L = math.hypot(ux, uy)
    if L == 0:
        return

    ex, ey = ux / L, uy / L

    left_len = L * math.cos(alpha)
    lx, ly = rotate(ex, ey, alpha)
    lx, ly = lx * left_len, ly * left_len

    right_len = L * math.sin(alpha)
    rx, ry = rotate(ex, ey, alpha - math.pi / 2)
    rx, ry = rx * right_len, ry * right_len

    draw_pythagoras(ax, p3[0], p3[1], lx, ly, depth - 1, alpha_deg)

    p_right = (p3[0] + lx, p3[1] + ly)
    draw_pythagoras(ax, p_right[0], p_right[1], rx, ry, depth - 1, alpha_deg)


def get_depth(default=10, min_v=1, max_v=14):
    s = input(f"Введіть рівень рекурсії ({min_v}..{max_v}) [за замовчуванням {default}]: ").strip()
    if not s:
        return default
    try:
        d = int(s)
    except ValueError:
        return default
    return max(min_v, min(max_v, d))


if __name__ == "__main__":
    depth = get_depth(default=10, min_v=1, max_v=14)

    fig, ax = plt.subplots(figsize=(8, 8))
    ax.set_aspect("equal", adjustable="box")
    ax.axis("off")

    draw_pythagoras(ax, x=-0.5, y=0.0, ux=1.0, uy=0.0, depth=depth, alpha_deg=45)

    plt.show()
