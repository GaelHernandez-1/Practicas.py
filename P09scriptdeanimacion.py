# gael oswaldo hernandez rivera
import pygame
import sys

# Inicializar pygame
pygame.init()

# Configuración de la ventana
width, height = 800, 500
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Animación gráfica - Pelota rebotando")

# Colores
BLACK = (0, 0, 0)
BLUE = (50, 150, 255)

# Propiedades de la pelota
x, y = 100, 100
radius = 20
speed_x, speed_y = 4, 3

clock = pygame.time.Clock()

# Loop principal
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Movimiento
    x += speed_x
    y += speed_y

    # Rebote en bordes
    if x - radius <= 0 or x + radius >= width:
        speed_x *= -1
    if y - radius <= 0 or y + radius >= height:
        speed_y *= -1

    # Dibujar
    screen.fill(BLACK)
    pygame.draw.circle(screen, BLUE, (x, y), radius)

    # Actualizar pantalla
    pygame.display.flip()
    clock.tick(60)