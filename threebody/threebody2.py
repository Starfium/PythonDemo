import pygame
import math
import sys

# 万有引力常数
g = 6.67430e-11

def yinli(x, y, m1, m2):
    r2 = x * x + y * y
    if r2 == 0.0:
        return [0.0, 0.0]
    f = g * (m1 * m2) / r2
    r = math.sqrt(r2)
    fx = f * (x / r)
    fy = f * (y / r)
    return [fx, fy]

class Body:
    def __init__(self, pos, m, a, v, color):
        self.pos = [float(pos[0]), float(pos[1])]
        self.m = m
        self.a = 0
        self.v = [float(v[0]), float(v[1])]
        self.color = color

pygame.init()
screen = pygame.display.set_mode((800, 600))
clock = pygame.time.Clock()

# 显示缩放（米 -> 像素）
SCALE = 1e9  # 每个像素代表 1e10 米，按需调整

# 时间步长（秒）
dt = 200000.0

def update_bodies(bodies):
    n = len(bodies)
    forces = [[0.0, 0.0] for _ in range(n)]
    for i, b1 in enumerate(bodies):
        for j, b2 in enumerate(bodies):
            if i == j:
                continue
            dx = b2.pos[0] - b1.pos[0]
            dy = b2.pos[1] - b1.pos[1]
            fx, fy = yinli(dx, dy, b1.m, b2.m)
            forces[i][0] += fx
            forces[i][1] += fy

    for i, b in enumerate(bodies):
        ax = forces[i][0] / b.m
        ay = forces[i][1] / b.m
        b.v[0] += ax * dt
        b.v[1] += ay * dt

    for b in bodies:
        b.pos[0] += b.v[0] * dt
        b.pos[1] += b.v[1] * dt
        if b.pos[0] < 0:
            b.pos[0] = 0
            b.v[0] = -0.2 * b.v[0]
        if b.pos[1] < 0:
            b.pos[1] = 0
            b.v[1] = -0.2 * b.v[1]
        if b.pos[0] > 800 * SCALE:
            b.pos[0] = 800 * SCALE
            b.v[0] = -0.2 * b.v[0]
        if b.pos[1] > 600 * SCALE:
            b.pos[1] = 600 * SCALE
            b.v[1] = -0.2 * b.v[1]

def display_bodies(screen, bodies):
    screen.fill((0, 0, 0))
    for b in bodies:
        sx = int(b.pos[0] / SCALE)
        sy = int(b.pos[1] / SCALE)
        # 只在屏幕范围内绘制，避免不可见或溢出坐标
        if 0 <= sx < 800 and 0 <= sy < 600:
            pygame.draw.circle(screen, b.color, (sx, sy), max(1, int(b.a)))
    pygame.display.flip()

# 修正后的初始数值（位置 ~ e11 m，速度 ~ e4 m/s）
bodies = [
    #Body([4.00e11, 3.00e11], 2.0e30, 6, [0.0, -3.0e4], (255, 0, 0)),
    Body([5.20e11, 5.00e11], 3.0e30, 6, [0,0], (0, 255, 0)),
    Body([3.20e11, 3.50e11], 1.5e2, 6, [-2.0e4,  0.0], (0, 0, 255))
]

# 简单启动信息（可删除）
print("SCALE=", SCALE, "dt=", dt)
for i, b in enumerate(bodies):
    print(i, int(b.pos[0]/SCALE), int(b.pos[1]/SCALE), "v=", b.v)

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
    update_bodies(bodies)
    display_bodies(screen, bodies)
    clock.tick(60)