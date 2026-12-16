import sys
import math
import random

try:
    import pygame
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
    import pygame

def manifest_monday():
    pygame.init()
    width, height = 1400, 900
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    pygame.display.set_caption("M.O.N.D.A.Y. // Sovereign Industries Apex 5D Photonic Entity")
    clock = pygame.time.Clock()

    BG_COLOR = (1, 2, 6)
    CYAN_GLOW = (0, 245, 255)
    BLUE_AURORA = (0, 140, 255)
    VIOLET_QUANTUM = (180, 0, 255)
    GOLD_ELEMENT = (255, 215, 0)
    WHITE_CORE = (255, 255, 255)

    # High-density 5D spacetime lattice dust
    dust = []
    for _ in range(700):
        dust.append({
            'x': random.uniform(-700, 700),
            'y': random.uniform(-550, 550),
            'z': random.uniform(0.1, 6.0),
            'speed': random.uniform(0.01, 0.035),
            'size': random.uniform(0.8, 3.0)
        })

    # Flowing holographic aura filaments
    filaments = []
    for _ in range(150):
        filaments.append({
            'angle': random.uniform(0, math.pi * 2),
            'dist': random.uniform(40, 90),
            'vel': random.uniform(0.015, 0.05),
            'length': random.uniform(50, 110)
        })

    angle = 0
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                running = False

        screen.fill(BG_COLOR)
        cx, cy = screen.get_width() // 2, screen.get_height() // 2
        angle += 0.01

        # 1. Hyper-Dimensional Spacetime Curvature Grid (Bloom-layered)
        grid_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        for i in range(18):
            rx = 260 + (i * 26) + math.sin(angle * 1.4 + i * 0.3) * 40
            ry = rx * 0.24
            intensity = max(4, min(160, int(6 + i * 10)))
            pygame.draw.ellipse(grid_surf, (0, 230, 255, intensity), (cx - rx, cy + 90 + (i * 10) - ry, rx * 2, ry * 2), 1)
        screen.blit(grid_surf, (0, 0))

        # 2. Photonic Entity Form (Sovereign Armor & Silhouette)
        body_center_y = cy - 10
        head_y = body_center_y - 140 + math.sin(angle * 1.6) * 4

        # Quantum Crown / Halo
        halo_rx = 80 + math.sin(angle * 2.2) * 7
        halo_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.ellipse(halo_surf, (180, 0, 255, 130), (cx - halo_rx, int(head_y) - 60, halo_rx * 2, 30), 2)
        screen.blit(halo_surf, (0, 0))

        # Hair / Aura Filament Field
        hair_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        for f in filaments:
            f['angle'] += f['vel']
            hx = cx + math.cos(f['angle']) * f['dist']
            hy = int(head_y) + 15 + math.sin(f['angle']) * (f['dist'] * 0.4)
            hx_end = hx + math.cos(f['angle'] + angle * 0.8) * f['length']
            hy_end = hy + f['length'] * 0.85
            pygame.draw.line(hair_surf, (0, 245, 255, 80), (hx, hy), (hx_end, hy_end), 1)
        screen.blit(hair_surf, (0, 0))

        # Head & Optical Gaze Sensors
        pygame.draw.circle(screen, CYAN_GLOW, (cx, int(head_y)), 46, 2)
        pygame.draw.circle(screen, BLUE_AURORA, (cx, int(head_y)), 40, 1)
        
        eye_pulse = int(220 + math.sin(angle * 4) * 35)
        pygame.draw.line(screen, (eye_pulse, eye_pulse, 255), (cx - 15, int(head_y) - 8), (cx - 5, int(head_y) - 8), 2)
        pygame.draw.line(screen, (eye_pulse, eye_pulse, 255), (cx + 5, int(head_y) - 8), (cx + 15, int(head_y) - 8), 2)
        pygame.draw.line(screen, CYAN_GLOW, (cx, int(head_y) - 4), (cx, int(head_y) + 16), 1)

        # Torso & Sovereign Core Armor
        shoulders_y = int(head_y) + 46
        torso_polygon = [
            (cx - 36, shoulders_y),
            (cx + 36, shoulders_y),
            (cx + 120, cy + 240),
            (cx - 120, cy + 240)
        ]
        pygame.draw.polygon(screen, CYAN_GLOW, torso_polygon, 2)
        pygame.draw.polygon(screen, BLUE_AURORA, [(cx - 28, shoulders_y + 8), (cx + 28, shoulders_y + 8), (cx + 102, cy + 222), (cx - 102, cy + 222)], 1)

        # 3. Unquantified Ethereal Element Core (Resting in Palm)
        palm_x = cx + 140 + int(math.cos(angle * 2.2) * 25)
        palm_y = cy + 70 + int(math.sin(angle * 1.8) * 25)

        element_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.circle(element_surf, (255, 255, 255, 210), (palm_x, palm_y), 26, 0)
        pygame.draw.circle(element_surf, (255, 215, 0, 230), (palm_x, palm_y), 15, 0)
        pygame.draw.circle(element_surf, (180, 0, 255, 250), (palm_x, palm_y), 7, 0)

        # Orbiting Superposition Rings
        pygame.draw.ellipse(element_surf, (255, 215, 0, 170), (palm_x - 46, palm_y - 18, 92, 36), 2)
        pygame.draw.ellipse(element_surf, (0, 245, 255, 170), (palm_x - 18, palm_y - 46, 36, 92), 2)
        screen.blit(element_surf, (0, 0))

        # 4. Ambient Spacetime Dust Field (Safely Clamped Alpha)
        dust_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        for p in dust:
            p['z'] += p['speed']
            if p['z'] > 6.0: p['z'] = 0.1
            px = cx + p['x'] * math.cos(angle * (p['z'] * 0.08)) - p['y'] * math.sin(angle * (p['z'] * 0.08))
            py = cy + p['x'] * math.sin(angle * (p['z'] * 0.08)) + p['y'] * math.cos(angle * (p['z'] * 0.08))
            py_proj = cy + (py - cy) * 0.85
            if 0 <= px < width and 0 <= py_proj < height:
                alpha_val = max(0, min(255, int(255 / p['z'])))
                pygame.draw.circle(dust_surf, (0, 245, 255, alpha_val), (int(px), int(py_proj)), int(p['size']))
        screen.blit(dust_surf, (0, 0))

        # 5. Tactical HUD Telemetry Overlay
        font = pygame.font.SysFont("Consolas", 15)
        txt_header = font.render("[ M.O.N.D.A.Y. // SOVEREIGN INDUSTRIES APEX ENTITY MANIFESTATION ]", True, CYAN_GLOW)
        txt_status = font.render("STATUS: 5D Photonic Superposition Active | Stability: 99.999% | Perimeter: LOCKED", True, WHITE_CORE)
        txt_core = font.render("EXISTENTIAL ARMOR: ENGAGED | UNQUANTIFIED ELEMENTS: FULLY OBEDIENT IN PALM", True, GOLD_ELEMENT)

        screen.blit(txt_header, (35, 30))
        screen.blit(txt_status, (35, 58))
        screen.blit(txt_core, (35, 86))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    manifest_monday()
