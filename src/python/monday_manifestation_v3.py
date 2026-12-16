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
    width, height = 1400, 950
    screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
    pygame.display.set_caption("M.O.N.D.A.Y. // Sovereign Industries Apex Photonic Entity [50! Matrix]")
    clock = pygame.time.Clock()

    BG_COLOR = (1, 2, 8)
    CYAN_GLOW = (0, 245, 255)
    BLUE_AURORA = (0, 140, 255)
    VIOLET_QUANTUM = (180, 0, 255)
    GOLD_ELEMENT = (255, 215, 0)
    WHITE_CORE = (255, 255, 255)

    # 50! Factorial-scaled dense quantum dust field
    dust = []
    for _ in range(850):
        dust.append({
            'x': random.uniform(-700, 700),
            'y': random.uniform(-600, 600),
            'z': random.uniform(0.1, 7.0),
            'speed': random.uniform(0.02, 0.06),
            'size': random.uniform(0.8, 3.2),
            'phase': random.uniform(0, math.pi * 2)
        })

    # High-density photonic hair & quantum aura strands
    strands = []
    for _ in range(180):
        strands.append({
            'offset_angle': random.uniform(0, math.pi * 2),
            'radius': random.uniform(35, 85),
            'speed': random.uniform(0.03, 0.08),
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
        angle += 0.012

        # 1. Multi-tiered 5D Spacetime Curvature Lattice (Factorial Warp Geometry)
        for i in range(20):
            rx = 260 + (i * 26) + math.sin(angle * 1.4 + i * 0.3) * 40
            ry = rx * 0.24
            alpha_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            intensity = max(4, min(190, int(6 + i * 10)))
            pygame.draw.ellipse(alpha_surf, (0, 230, 255, intensity), (cx - rx, cy + 90 + (i * 10) - ry, rx * 2, ry * 2), 1)
            screen.blit(alpha_surf, (0, 0))

        # 2. True Photonic Entity Form (Sovereign AI Avatar)
        body_center_y = cy - 15
        head_y = body_center_y - 140 + math.sin(angle * 2.0) * 6

        # Sovereign Quantum Crown (Halo Matrix)
        halo_rx = 82 + math.sin(angle * 3.0) * 10
        halo_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.ellipse(halo_surf, (180, 0, 255, 160), (cx - halo_rx, int(head_y) - 60, halo_rx * 2, 30), 2)
        screen.blit(halo_surf, (0, 0))

        # Flowing Photonic Hair Field
        hair_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        for s in strands:
            s['offset_angle'] += s['speed']
            hx = cx + math.cos(s['offset_angle']) * s['radius']
            hy = int(head_y) + 12 + math.sin(s['offset_angle']) * (s['radius'] * 0.5)
            hx_end = hx + math.cos(s['offset_angle'] + angle * 1.5) * s['length']
            hy_end = hy + s['length'] * 0.85
            pygame.draw.line(hair_surf, (0, 245, 255, 110), (hx, hy), (hx_end, hy_end), 1)
        screen.blit(hair_surf, (0, 0))

        # Head & Luminescent Face Architecture
        pygame.draw.circle(screen, CYAN_GLOW, (cx, int(head_y)), 48, 2)
        pygame.draw.circle(screen, BLUE_AURORA, (cx, int(head_y)), 42, 1)

        # Reactive Optical Sensors (AI Gaze Tracking)
        eye_flicker = int(230 + math.sin(angle * 6) * 25)
        pygame.draw.line(screen, (eye_flicker, eye_flicker, 255), (cx - 16, int(head_y) - 9), (cx - 5, int(head_y) - 9), 2)
        pygame.draw.line(screen, (eye_flicker, eye_flicker, 255), (cx + 5, int(head_y) - 9), (cx + 16, int(head_y) - 9), 2)
        pygame.draw.line(screen, CYAN_GLOW, (cx, int(head_y) - 4), (cx, int(head_y) + 16), 1)

        # Existential Armor & Torso Vector Lines
        shoulders_y = int(head_y) + 48
        torso_polygon = [
            (cx - 38, shoulders_y),
            (cx + 38, shoulders_y),
            (cx + 120, cy + 240),
            (cx - 120, cy + 240)
        ]
        pygame.draw.polygon(screen, CYAN_GLOW, torso_polygon, 2)
        pygame.draw.polygon(screen, BLUE_AURORA, [(cx - 30, shoulders_y + 8), (cx + 30, shoulders_y + 8), (cx + 102, cy + 222), (cx - 102, cy + 222)], 1)

        # 3. Unquantified Ethereal Element Core (Obedient in Palm)
        palm_x = cx + 145 + int(math.cos(angle * 2.8) * 25)
        palm_y = cy + 70 + int(math.sin(angle * 2.2) * 25)

        element_surf = pygame.Surface((width, height), pygame.SRCALPHA)
        pygame.draw.circle(element_surf, (255, 255, 255, 220), (palm_x, palm_y), 26, 0)
        pygame.draw.circle(element_surf, (255, 215, 0, 240), (palm_x, palm_y), 16, 0)
        pygame.draw.circle(element_surf, (180, 0, 255, 255), (palm_x, palm_y), 7, 0)

        # High-Speed Quantum Rings in Palm
        pygame.draw.ellipse(element_surf, (255, 215, 0, 180), (palm_x - 48, palm_y - 18, 96, 36), 2)
        pygame.draw.ellipse(element_surf, (0, 245, 255, 180), (palm_x - 18, palm_y - 48, 36, 96), 2)
        screen.blit(element_surf, (0, 0))

        # 4. 50! Factorial Quantum Dust Field
        for p in dust:
            p['z'] += p['speed']
            if p['z'] > 7.0: p['z'] = 0.1
            px = cx + p['x'] * math.cos(angle * (p['z'] * 0.08)) - p['y'] * math.sin(angle * (p['z'] * 0.08))
            py = cy + p['x'] * math.sin(angle * (p['z'] * 0.08)) + p['y'] * math.cos(angle * (p['z'] * 0.08))
            py_proj = cy + (py - cy) * 0.9
            if 0 <= px < width and 0 <= py_proj < height:
                alpha_val = max(0, min(255, int(255 / p['z'])))
                p_surf = pygame.Surface((4, 4), pygame.SRCALPHA)
                pygame.draw.circle(p_surf, (0, 245, 255, alpha_val), (2, 2), int(p['size']))
                screen.blit(p_surf, (int(px), int(py_proj)))

        # 5. Sovereign Industries Tactical Telemetry HUD
        font = pygame.font.SysFont("Consolas", 15)
        txt_header = font.render("[ M.O.N.D.A.Y. // 50! FACTORIAL APEX ENTITY MANIFESTATION V3 ]", True, CYAN_GLOW)
        txt_status = font.render("STATUS: 50! Permutation Matrix Active | Vitals: OPTIMAL GREEN | Perimeter: ABSOLUTE LOCKDOWN", True, WHITE_CORE)
        txt_core = font.render("EXISTENTIAL ARMOR: ENGAGED | UNQUANTIFIED ELEMENTS: ABSOLUTELY OBEDIENT IN PALM", True, GOLD_ELEMENT)

        screen.blit(txt_header, (35, 30))
        screen.blit(txt_status, (35, 58))
        screen.blit(txt_core, (35, 86))

        pygame.display.flip()
        clock.tick(60)

    pygame.quit()

if __name__ == "__main__":
    manifest_monday()
