import pygame
import math
import sys

# 定义颜色
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
COLORS = [(255,0,0), (0,255,0), (0,0,255)]

# 天体类
class Body:
    def __init__(self, m, v, pos):
        self.m = m
        self.v = v  # [vx, vy]
        self.pos = pos  # [x, y]

def compute_force(b1, b2, G=1):
    dx = b2.pos[0] - b1.pos[0]
    dy = b2.pos[1] - b1.pos[1]
    r2 = dx**2 + dy**2
    r = math.sqrt(r2)
    if r == 0:
        return [0, 0]
    F = G * b1.m * b2.m / r2
    fx = F * dx / r
    fy = F * dy / r
    return [fx, fy]

def update(bodies, dt):
    forces = [ [0,0] for _ in bodies ]
    for i in range(len(bodies)):
        for j in range(len(bodies)):
            if i != j:
                f = compute_force(bodies[i], bodies[j])
                forces[i][0] += f[0]
                forces[i][1] += f[1]
    for i, b in enumerate(bodies):
        ax = forces[i][0] / b.m
        ay = forces[i][1] / b.m
        b.v[0] += ax * dt*100
        b.v[1] += ay * dt*100
        b.pos[0] += b.v[0] * dt
        b.pos[1] += b.v[1] * dt

# Pygame初始化
pygame.init()
size = width, height = 1000, 1000
screen = pygame.display.set_mode(size)
pygame.display.set_caption("三体问题模拟")

# 初始化三个天体
b1 = Body(70, [0, 1], [40, 300])
b2 = Body(300, [1, 0], [500, 300])
b3 = Body(100, [0, -1], [450, 400])
bodies = [b1, b2, b3]

clock = pygame.time.Clock()
dt = 0.5

# 轨迹记录
tracks = [[], [], []]

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    update(bodies, dt)

    screen.fill(BLACK)
    for i, b in enumerate(bodies):
        x, y = int(b.pos[0]), int(b.pos[1])
        pygame.draw.circle(screen, COLORS[i], (x, y), 8)
        tracks[i].append((x, y))
        if len(tracks[i]) > 500:
            tracks[i].pop(0)
        if len(tracks[i]) > 2:
            pygame.draw.lines(screen, COLORS[i], False, tracks[i], 2)

    pygame.display.flip()
    clock.tick(60)