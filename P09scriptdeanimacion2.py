# gael oswaldo hernandez rivera
import pygame
import random
import math

pygame.init()

# Ventana
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animación de partículas - Fuegos artificiales")

clock = pygame.time.Clock()

# Clase partícula
class Particle:
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.angle = random.uniform(0, 2 * math.pi)
        self.speed = random.uniform(2, 6)
        self.life = random.randint(30, 60)
        self.color = [random.randint(100, 255) for _ in range(3)]

    def update(self):
        self.x += math.cos(self.angle) * self.speed
        self.y += math.sin(self.angle) * self.speed
        self.life -= 1
        self.speed *= 0.98  # fricción

    def draw(self, surface):
        if self.life > 0:
            pygame.draw.circle(surface, self.color, (int(self.x), int(self.y)), 3)

particles = []

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # Crear explosión al hacer clic
        if event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            for _ in range(100):
                particles.append(Particle(mx, my))

    # Actualizar partículas
    for p in particles[:]:
        p.update()
        if p.life <= 0:
            particles.remove(p)

    # Dibujar partículas
    for p in particles:
        p.draw(screen)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()