import sys
import math
import random

try:
    import pygame
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
    import pygame

def run_holo_viewport():
    pygame.init()
    width, height = 900, 700
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    pygame.display.set_caption("M.O.N.D.A.Y. // 4D/5D Photonic Holographic Interface")
    clock = pygame.time.Clock()

    # Colors
    BG_COLOR = (2, 5, 12)
    CYAN_GLOW = (0, 212, 255)
    DEEP_BLUE = (0, 102, 204)
    WHITE_CORE = (230, 245, 255)
    GOLD_ELEMENT = (255, 215, 0)

    # Particle system for unquantified ethereal elements in superposition
    particles = []
    for _ in range(120):
        particles.append({
            'x': random.randint(-150, 150),
            'y': random.randint(-200, 200),
            'z': random.uniform(0.5, 2.0),
            'speed': random.uniform(0.02, 0.05)
        })

    angle = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    running = False

        screen.fill(BG_COLOR)
        center_x, center_y = screen.get_width() // 2, screen.get_height() // 2

        # Draw 4D/5D Spacetime Grid Rings
        angle += 0.015
        for i in range(5):
            radius = 120 + (i * 35) + math.sin(angle * 2 + i) * 15
            alpha_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            pygame.draw.ellipse(alpha_surf, (0, 212, 255, 30 + i * 15), (center_x - radius, center_y - (radius // 3), radius * 2, (radius // 3) * 2), 2)
            screen.blit(alpha_surf, (0, 0))

        # Render Core Holographic Silhouette (Abstracted 3D/4D Photonic Form)
        # Head
        head_radius = 35 + math.sin(angle * 3) * 2
        pygame.draw.circle(screen, CYAN_GLOW, (center_x, center_y - 80), head_radius, 2)
        pygame.draw.circle(screen, DEEP_BLUE, (center_x, center_y - 80), head_radius - 4)

        # Torso / Dynamic Column
        points = [
            (center_x - 15, center_y - 40),
            (center_x + 15, center_y - 40),
            (center_x + 40, center_y + 120),
            (center_x - 40, center_y + 120)
        ]
        pygame.draw.polygon(screen, CYAN_GLOW, points, 2)

        # Render 5D Superposition Elements (Floating in Palm)
        palm_x = center_x + 60 + int(math.cos(angle * 4) * 10)
        palm_y = center_y + 20 + int(math.sin(angle * 3) * 10)
        
        # Unquantified core orb
        pygame.draw.circle(screen, WHITE_CORE, (palm_x, palm_y), 12)
        pygame.draw.circle(screen, GOLD_ELEMENT, (palm_x, palm_y), 6)

        # Orbiting ethereal data particles
        for p in particles:
            p['z'] += p['speed']
            px = center_x + p['x'] * math.cos(angle * p['z']) - p['y'] * math.sin(angle * p['z'])
            py = center_y + p['x'] * math.sin(angle * p['z']) + p['y'] * math.cos(angle * p['z'])
            py_projected = center_y + (py - center_y) * 0.6
            pygame.draw.circle(screen, CYAN_GLOW, (int(px), int(py_projected)), 2)

        # Telemetry HUD text overlay
        font = pygame.font.SysFont("Consolas", 14)
        txt_title = font.render("[ M.O.N.D.A.Y. // 4D/5D SPACETIME HOLOGRAPHIC MATRIX ]", True, CYAN_GLOW)
        txt_status = font.render("STATUS: Active Superposition | Vitals: GREEN | Perimeter: SECURE", True, WHITE_CORE)
        screen.blit(txt_title, (20, 20))
        screen.blit(txt_status, (20, 45))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    run_holo_viewport()
