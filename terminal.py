import pygame
import random
import sys
import psutil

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
                sys.exit()

        # get system data
        cpu_load = 0.85
        # psutil.cpu_percent() / 100.0
        display_surface.fill(BG_COLOR)

        load_text = font.render(f"SYSTEM LOAD: {cpu_load*100:.1f}%", True, TEXT_COLOR)
        display_surface.blit(load_text, (50, 50))

        if cpu_load > 0.7:
            if (pygame.time.get_ticks() // 500) % 2 == 0:
                warning_color = (255, 0, 0)
            else:
                warning_color = (50, 255, 50)
            
            warning = font.render("!! CRITICAL OVERLOAD !!", True, warning_color)
            display_surface.blit(warning, (50,90))
        
        display_surface.blit(scanline_surf, (0,0))

        offset_x = 0
        offset_y = 0

        if random.random() < cpu_load:
            num_tears = int(10 * cpu_load)

            for _ in range(num_tears):
                slice_y = random.randint(0, HEIGHT - 20)
                slice_height = random.randint(2, 15)

                shift_x = random.randint(-25, 25)
                
                tear_rect = pygame.Rect(0, slice_y, WIDTH, slice_height)
                tear_slice = screen.subsurface(tear_rect).copy()

                screen.blit(tear_slice, (shift_x, slice_y))
            # offset_x = random.randint(-5, 5) * cpu_load
            # offset_y = random.randint(-3, 3) * cpu_load

        # glow_text = font.render("Sentinel Terminal v0.1", True, (0, 100, 0))
        # main_text = font.render("Sentinel Terminal v0.1", True, TEXT_COLOR)
        # display_surface.blit(glow_text, (52, 52))
        # display_surface.blit(main_text, (50, 50))

        # display_surface.blit(scanline_surf, (0, 0))

        screen.fill((0,0,0))
        screen.blit(display_surface, (offset_x, offset_y))

        pygame.display.flip()
        clock.tick(60)

if __name__ == "__main__":
    run_terminal()
