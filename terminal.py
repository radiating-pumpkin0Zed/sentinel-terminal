import pygame
import random
import sys

# Initilize Pygame 
pygame.init()

# Window Settings
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Sentinel Terminal v0.1")

#Visual Settings
BG_COLOR = (5, 5, 20)
TEXT_COLOR = (50, 255, 50)
FONT_SIZE = 24

# Load a monospace font
font = pygame.font.SysFont("Courier", FONT_SIZE)

scanline_surf = pygame.Surface((WIDTH, HEIGHT), pygame.SRCALPHA)
for y in range(0, HEIGHT, 4):
    pygame.draw.line(scanline_surf, (0,0,0,40), (0,y), (WIDTH, y))

def run_terminal():
    clock = pygame.time.Clock()

    #Create virtual canvas
    display_surface = pygame.Surface((WIDTH, HEIGHT))

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.quit()

        display_surface.fill(BG_COLOR)

        glow_text = font.render("Sentinel Terminal v0.1", True, (0, 100, 0))
        main_text = font.render("Sentinel Terminal v0.1", True, TEXT_COLOR)
        display_surface.blit(glow_text, (52, 52))
        display_surface.blit(main_text, (50, 50))

        display_surface.blit(scanline_surf, (0, 0))

        offset_x = 0
        offset_y = 0

        if random.random() < 0.1:
            offset_x = random.randint(-2,2)
            offset_y = random.randint(-1,1)

        screen.fill((0,0,0))
        screen.blit(display_surface, (offset_x, offset_y))

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    run_terminal()