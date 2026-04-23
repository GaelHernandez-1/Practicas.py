# gael oswaldo hernandez rivera
import pygame
import random
import math

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animación - Boids (enjambre)")

clock = pygame.time.Clock()

NUM_BOIDS = 40

class Boid:
    def __init__(self):
        self.x = random.randint(0, WIDTH)
        self.y = random.randint(0, HEIGHT)
        self.vx = random.uniform(-2, 2)
        self.vy = random.uniform(-2, 2)

    def move(self, boids):
        # Reglas
        align_x, align_y = 0, 0
        coh_x, coh_y = 0, 0
        sep_x, sep_y = 0, 0
        total = 0

        for other in boids:
            dist = math.hypot(self.x - other.x, self.y - other.y)
            if other != self and dist < 80:
                align_x += other.vx
                align_y += other.vy
                coh_x += other.x
                coh_y += other.y

                if dist < 30:
                    sep_x += self.x - other.x
                    sep_y += self.y - other.y

                total += 1

        if total > 0:
            # Alineación
            align_x /= total
            align_y /= total

            # Cohesión
            coh_x = (coh_x / total - self.x) * 0.01
            coh_y = (coh_y / total - self.y) * 0.01

            # Separación
            sep_x *= 0.05
            sep_y *= 0.05

            self.vx += align_x * 0.05 + coh_x + sep_x
            self.vy += align_y * 0.05 + coh_y + sep_y

        # Limitar velocidad
        speed = math.hypot(self.vx, self.vy)
        if speed > 4:
            self.vx = (self.vx / speed) * 4
            self.vy = (self.vy / speed) * 4

        self.x += self.vx
        self.y += self.vy

        # Bordes (wrap)
        if self.x < 0: self.x = WIDTH
        if self.x > WIDTH: self.x = 0
        if self.y < 0: self.y = HEIGHT
        if self.y > HEIGHT: self.y = 0

    def draw(self):
        pygame.draw.circle(screen, (200, 255, 200), (int(self.x), int(self.y)), 3)


boids = [Boid() for _ in range(NUM_BOIDS)]

running = True
while running:
    screen.fill((10, 10, 30))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    for b in boids:
        b.move(boids)
        b.draw()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()