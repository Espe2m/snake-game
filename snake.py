
# Juego Snake en Python usando pygame
import pygame
import random
import sys

# Inicializar pygame
pygame.init()

# Colores
NEGRO = (0, 0, 0)
VERDE = (0, 255, 0)
ROJO = (255, 0, 0)
BLANCO = (255, 255, 255)

# Tamaño de la ventana y bloque
ANCHO = 600
ALTO = 600
TAM_BLOQUE = 20

ventana = pygame.display.set_mode((ANCHO, ALTO))
pygame.display.set_caption('Snake Game')

reloj = pygame.time.Clock()

fuente = pygame.font.SysFont('Arial', 24)

def dibujar_snake(serpiente):
    for bloque in serpiente:
        pygame.draw.rect(ventana, VERDE, (bloque[0], bloque[1], TAM_BLOQUE, TAM_BLOQUE))

def dibujar_comida(pos):
    pygame.draw.rect(ventana, ROJO, (pos[0], pos[1], TAM_BLOQUE, TAM_BLOQUE))

def mostrar_puntaje(score, high_score):
    texto = fuente.render(f'Score: {score}  High Score: {high_score}', True, BLANCO)
    ventana.blit(texto, [10, 10])

def juego():
    x = ANCHO // 2
    y = ALTO // 2
    dx = 0
    dy = 0
    serpiente = [(x, y)]
    longitud = 1
    comida = (random.randrange(0, ANCHO, TAM_BLOQUE), random.randrange(0, ALTO, TAM_BLOQUE))
    score = 0
    high_score = 0

    while True:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            elif evento.type == pygame.KEYDOWN:
                if evento.key == pygame.K_UP and dy == 0:
                    dx = 0
                    dy = -TAM_BLOQUE
                elif evento.key == pygame.K_DOWN and dy == 0:
                    dx = 0
                    dy = TAM_BLOQUE
                elif evento.key == pygame.K_LEFT and dx == 0:
                    dx = -TAM_BLOQUE
                    dy = 0
                elif evento.key == pygame.K_RIGHT and dx == 0:
                    dx = TAM_BLOQUE
                    dy = 0

        if dx != 0 or dy != 0:
            x += dx
            y += dy
            serpiente.append((x, y))
            if len(serpiente) > longitud:
                serpiente.pop(0)

        ventana.fill(NEGRO)
        dibujar_snake(serpiente)
        dibujar_comida(comida)
        mostrar_puntaje(score, high_score)
        pygame.display.flip()

        # Colisión con comida
        if (x, y) == comida:
            comida = (random.randrange(0, ANCHO, TAM_BLOQUE), random.randrange(0, ALTO, TAM_BLOQUE))
            longitud += 1
            score += 10
            if score > high_score:
                high_score = score

        # Colisión con bordes
        if x < 0 or x >= ANCHO or y < 0 or y >= ALTO:
            x = ANCHO // 2
            y = ALTO // 2
            dx = 0
            dy = 0
            serpiente = [(x, y)]
            longitud = 1
            score = 0

        # Colisión con sí mismo
        if len(serpiente) > 1 and (x, y) in serpiente[:-1]:
            x = ANCHO // 2
            y = ALTO // 2
            dx = 0
            dy = 0
            serpiente = [(x, y)]
            longitud = 1
            score = 0

        reloj.tick(15)

if __name__ == "__main__":
    juego()
