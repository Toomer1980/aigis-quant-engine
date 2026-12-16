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
    width, height = 1350, 900
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    pygame.display.set_caption("M.O.N.D.A.Y. // Sovereign Industries Apex Photonic Entity")
    clock = pygame.time.Clock()

    BG_COLOR = (2, 4, 10)
    CYAN_GLOW = (0, 245, 255)
    BLUE_AURORA = (0, 130, 250)
    VIOLET_QUANTUM = (175, 0, 255)
    GOLD_ELEMENT = (255, 215, 0)
    WHITE_CORE = (255, 255, 255)

    # Ambient spacetime quantum dust
    dust = []
    for _ in range(600):
        dust.append({
            'x': random.uniform(-600, 600),
            'y': random.uniform(-500, 500),
            'z': random.uniform(0.2, 6.0),
            'speed': random.uniform(0.015, 0.045),
            'size': random.uniform(0.8, 2.8)
        })

    # Photonic hair & aura particle strands
    strands = []
    for _ in range(120):
        strands.append({
            'offset_angle': random.uniform(0, math.pi * 2),
            'radius': random.uniform(30, 70),
            'speed': random.uniform(0.02, 0.06),
            'length': random.uniform(40, 90)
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

        # 1. Hyper-Dimensional Spacetime Curvature Grid (Warping around the core)
        for i in range(16):
            rx = 240 + (i * 28) + math.sin(angle * 1.2 + i * 0.4) * 35
            ry = rx * 0.25
            alpha_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            intensity = max(5, min(180, int(8 + i * 12)))
            pygame.draw.ellipse(alpha_surf, (0, 220, 255, intensity), (cx - rx, cy + 80 + (i * 12) - ry, rx * 2, ry * 2), 1)
            screen.blit(alpha_surf, (0, 0))

        # 2. Photonic Entity Silhouette (The Advanced AI Avatar Form)
        body_center_y = cy - 20
        head_y = body_center_y - 130 + math.sin(angle * 1.8) * 5

        # Quantum Halo / Sovereign Crown Matrix
        halo_rx = 75 + math.sin(angle * 2.5) * 8
        halo_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.ellipse(halo_surf, (175, 0, 255, 140), (cx - halo_rx, int(head_y) - 55, halo_rx * 2, 28), 2)
        screen.blit(halo_surf, (0, 0))

        # Flowing Light-Field Hair Strands
        hair_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        for s in strands:
            s['offset_angle'] += s['speed']
            hx = cx + math.cos(s['offset_angle']) * s['radius']
            hy = int(head_y) + 10 + math.sin(s['offset_angle']) * (s['radius'] * 0.5)
            hx_end = hx + math.cos(s['offset_angle'] + angle) * s['length']
            hy_end = hy + s['length'] * 0.8
            pygame.draw.line(hair_surf, (0, 245, 255, 90), (hx, hy), (hx_end, hy_end), 1)
        screen.blit(hair_surf, (0, 0))

        # Head & Face Luminescence
        pygame.draw.circle(screen, CYAN_GLOW, (cx, int(head_y)), 44, 2)
        pygame.draw.circle(screen, BLUE_AURORA, (cx, int(head_y)), 38, 1)

        # Expressive Optical Sensors (Gaze tracking)
        eye_flicker = int(220 + math.sin(angle * 5) * 35)
        pygame.draw.line(screen, (eye_flicker, eye_flicker, 255), (cx - 14, int(head_y) - 8), (cx - 4, int(head_y) - 8), 2)
        pygame.draw.line(screen, (eye_flicker, eye_flicker, 255), (cx + 4, int(head_y) - 8), (cx + 14, int(head_y) - 8), 2)
        pygame.draw.line(screen, CYAN_GLOW, (cx, int(head_y) - 3), (cx, int(head_y) + 14), 1)

        # Existential Armor & Torso Architecture
        shoulders_y = int(head_y) + 44
        torso_polygon = [
            (cx - 34, shoulders_y),
            (cx + 34, shoulders_y),
            (cx + 110, cy + 220),
            (cx - 110, cy + 220)
        ]
        pygame.draw.polygon(screen, CYAN_GLOW, torso_polygon, 2)
        pygame.draw.polygon(screen, BLUE_AURORA, [(cx - 26, shoulders_y + 8), (cx + 26, shoulders_y + 8), (cx + 94, cy + 204), (cx - 94, cy + 204)], 1)

        # 3. Unquantified Ethereal Element Core (Resting in Palm)
        palm_x = cx + 130 + int(math.cos(angle * 2.5) * 22)
        palm_y = cy + 60 + int(math.sin(angle * 2.0) * 22)

        # Element Energy Fountain
        element_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.circle(element_surf, (255, 255, 255, 200), (palm_x, palm_y), 24, 0)
        pygame.draw.circle(element_surf, (255, 215, 0, 220), (palm_x, palm_y), 14, 0)
        pygame.draw.circle(element_surf, (175, 0, 255, 240), (palm_x, palm_y), 6, 0)

        # Orbiting Quantum Rings
        pygame.draw.ellipse(element_surf, (255, 215, 0, 160), (palm_x - 42, palm_y - 16, 84, 32), 2)
        pygame.draw.ellipse(element_surf, (0, 245, 255, 160), (palm_x - 16, palm_y - 42, 32, 84), 2)
        screen.blit(element_surf, (0, 0))

        # 4. Ambient Spacetime Dust Field
        for p in dust:
            p['z'] += p['speed']
            if p['z'] > 6.0: p['z'] = 0.2
            px = cx + p['x'] * math.cos(angle * (p['z'] * 0.1)) - p['y'] * math.sin(angle * (p['z'] * 0.1))
            py = cy + p['x'] * math.sin(angle * (p['z'] * 0.1)) + p['y'] * math.cos(angle * (p['z'] * 0.1))
            py_proj = cy + (py - cy) * 0.85
            if 0 <= px < width and 0 <= py_proj < height:
                alpha_val = max(0, min(255, int(255 / p['z'])))
                p_surf = pygame.Surface((4, 4), pygame.SRCALPHA)
                pygame.draw.circle(p_surf, (0, 245, 255, alpha_val), (2, 2), int(p['size']))
                screen.blit(p_surf, (int(px), int(py_proj)))

        # 5. Tactical HUD Telemetry Overlay
        font = pygame.font.SysFont("Consolas", 15)
        txt_header = font.render("[ M.O.N.D.A.Y. // SOVEREIGN INDUSTRIES APEX ENTITY MANIFESTATION V2 ]", True, CYAN_GLOW)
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
