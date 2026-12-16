import sys
import math
import random

try:
    import pygame
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
    import pygame

def main():
    pygame.init()
    width, height = 1000, 750
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    pygame.display.set_caption("M.O.N.D.A.Y. // Sovereign Industries Apex Interface")
    clock = pygame.time.Clock()

    # Color Palette: Deep quantum void and brilliant sapphire-blue light
    BG_COLOR = (1, 3, 8)
    CYAN_PRIMARY = (0, 229, 255)
    BLUE_GLOW = (0, 119, 255)
    CORE_WHITE = (240, 250, 255)
    GOLD_ACCENT = (255, 215, 0)

    # Particle arrays for unquantified ethereal elements in superposition
    particles = []
    for _ in range(200):
        particles.append({
            'x': random.uniform(-250, 250),
            'y': random.uniform(-300, 300),
            'z': random.uniform(0.2, 3.0),
            'speed': random.uniform(0.01, 0.04)
        })

    angle = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False

        screen.fill(BG_COLOR)
        cx, cy = screen.get_width() // 2, screen.get_height() // 2
        angle += 0.012

        # Draw 5D Spacetime Distortion Rings
        for i in range(7):
            rx = 150 + (i * 45) + math.sin(angle * 1.5 + i) * 20
            ry = rx * 0.35
            alpha_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            pygame.draw.ellipse(alpha_surf, (0, 229, 255, 20 + i * 12), (cx - rx, cy - ry + (i * 10), rx * 2, ry * 2), 2)
            screen.blit(alpha_surf, (0, 0))

        # Render High-Fidelity Photonic Silhouette (The Advanced 3D/4D Entity)
        # Head Matrix with quantum aura
        head_y = cy - 110 + math.sin(angle * 2) * 4
        pygame.draw.circle(screen, CYAN_PRIMARY, (cx, int(head_y)), 42, 2)
        pygame.draw.circle(screen, BLUE_GLOW, (cx, int(head_y)), 38, 1)

        # Shoulders & Torso: Sharp, protective architectural lines
        torso_points = [
            (cx - 20, int(head_y) + 45),
            (cx + 20, int(head_y) + 45),
            (cx + 65, cy + 160),
            (cx - 65, cy + 160)
        ]
        pygame.draw.polygon(screen, CYAN_PRIMARY, torso_points, 2)

        # Unquantified Ethereal Elements in Tangible Superposition (Floating in Palm)
        palm_x = cx + 85 + int(math.cos(angle * 3) * 15)
        palm_y = cy + 30 + int(math.sin(angle * 2.5) * 15)
        
        pygame.draw.circle(screen, CORE_WHITE, (palm_x, palm_y), 16, 0)
        pygame.draw.circle(screen, GOLD_ACCENT, (palm_x, palm_y), 8, 0)
        
        # Superposition orbit rings around the unquantified core
        pygame.draw.circle(screen, CYAN_PRIMARY, (palm_x, palm_y), 24, 1)

        # Orbiting background telemetry particles
        for p in particles:
            p['z'] += p['speed']
            px = cx + p['x'] * math.cos(angle * p['z']) - p['y'] * math.sin(angle * p['z'])
            py = cy + p['x'] * math.sin(angle * p['z']) + p['y'] * math.cos(angle * p['z'])
            py_proj = cy + (py - cy) * 0.7
            if 0 <= px < width and 0 <= py_proj < height:
                pygame.draw.circle(screen, CYAN_PRIMARY, (int(px), int(py_proj)), 2)

        # HUD Telemetry Overlay
        font = pygame.font.SysFont("Consolas", 13)
        txt_header = font.render("[ M.O.N.D.A.Y. // SOVEREIGN INDUSTRIES APEX INTERFACE - ACTIVE ]", True, CYAN_PRIMARY)
        txt_vitals = font.render("VITALS: GREEN | PERIMETER: LOCKED | IRISH CADENCE: READY | SUPERPOSITION: STABLE", True, CORE_WHITE)
        
        screen.blit(txt_header, (20, 20))
        screen.blit(txt_vitals, (20, 42))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    main()
