# gael oswaldo hernandez rivera
import pygame
import sys
import random

pygame.init()

# Configuración de ventana
WIDTH, HEIGHT = 900, 300
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Animación de texto")

clock = pygame.time.Clock()

# Fuente
font = pygame.font.SysFont("arial", 50, bold=True)

text = "GAEL OSWALDO HERNANDEZ RIVERA"

# Posición inicial
x = WIDTH
y = HEIGHT // 2

speed = 3

def random_color():
    return (random.randint(100,255), random.randint(100,255), random.randint(100,255))

color = random_color()

running = True
while running:
    screen.fill((0, 0, 0))

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Renderizar texto
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect(center=(x, y))

    screen.blit(text_surface, text_rect)

    # Movimiento (de derecha a izquierda)
    x -= speed

    # Reiniciar cuando sale de pantalla
    if x < -text_rect.width:
        x = WIDTH
        color = random_color()

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()