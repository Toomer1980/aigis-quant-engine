import sys
import math
import random
import traceback

try:
    import pygame
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "pygame"])
    import pygame

def run_apex_interface():
    try:
        pygame.init()
        width, height = 1500, 950
        screen = pygame.display.set_mode((width, height), pygame.RESIZABLE)
        pygame.display.set_caption("M.O.N.D.A.Y. // Sovereign Industries Apex Neural & Photonic Interface")
        clock = pygame.time.Clock()

        BG_COLOR = (2, 4, 10)
        CYAN_PRIME = (0, 245, 255)
        BLUE_AURORA = (0, 120, 255)
        VIOLET_QUANTUM = (160, 32, 240)
        GOLD_ELEMENT = (255, 215, 0)
        WHITE_CORE = (245, 250, 255)

        nodes = []
        for _ in range(900):
            nodes.append({
                'x': random.uniform(-800, 800),
                'y': random.uniform(-600, 600),
                'z': random.uniform(0.2, 5.0),
                'speed': random.uniform(0.008, 0.03),
                'size': random.uniform(0.5, 2.5),
                'pulse': random.uniform(0, math.pi * 2)
            })

        filaments = []
        for _ in range(220):
            filaments.append({
                'theta': random.uniform(0, math.pi * 2),
                'radius': random.uniform(60, 160),
                'omega': random.uniform(0.01, 0.04),
                'length': random.uniform(40, 90)
            })

        try:
            font = pygame.font.SysFont("Consolas", 15)
        except Exception:
            font = pygame.font.Font(None, 20)

        t = 0
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT or (event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE):
                    running = False

            screen.fill(BG_COLOR)
            cx, cy = screen.get_width() // 2, screen.get_height() // 2
            t += 0.02

            grid_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            for i in range(22):
                rx = 300 + (i * 28) + math.sin(t * 1.2 + i * 0.25) * 35
                ry = rx * 0.22
                alpha = max(3, min(140, int(4 + i * 8)))
                pygame.draw.ellipse(grid_surf, (0, 220, 255, alpha), (cx - rx, cy + 120 + (i * 12) - ry, rx * 2, ry * 2), 1)
            screen.blit(grid_surf, (0, 0))

            face_y = cy - 80 + math.sin(t * 1.5) * 6
            
            aura_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            for r in range(120, 40, -15):
                a_val = int(3 + (120 - r) * 0.8)
                pygame.draw.circle(aura_surf, (0, 245, 255, a_val), (cx, int(face_y)), r, 1)
            screen.blit(aura_surf, (0, 0))

            pygame.draw.ellipse(screen, CYAN_PRIME, (cx - 55, int(face_y) - 65, 110, 135), 2)
            pygame.draw.ellipse(screen, BLUE_AURORA, (cx - 48, int(face_y) - 58, 96, 120), 1)

            eye_glow = int(210 + math.sin(t * 5) * 45)
            pygame.draw.line(screen, (eye_glow, eye_glow, 255), (cx - 22, int(face_y) - 12), (cx - 8, int(face_y) - 16), 2)
            pygame.draw.line(screen, (eye_glow, eye_glow, 255), (cx + 8, int(face_y) - 16), (cx + 22, int(face_y) - 12), 2)
            pygame.draw.line(screen, CYAN_PRIME, (cx, int(face_y) - 8), (cx, int(face_y) + 18), 1)
            pygame.draw.arc(screen, BLUE_AURORA, (cx - 16, int(face_y) + 20, 32, 18), math.pi, math.pi * 2, 1)

            hair_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            for f in filaments:
                f['theta'] += f['omega']
                hx = cx + math.cos(f['theta']) * f['radius']
                hy = int(face_y) - 20 + math.sin(f['theta']) * (f['radius'] * 0.5)
                hx_end = hx + math.cos(f['theta'] + t * 0.5) * f['length']
                hy_end = hy + f['length'] * 1.2
                pygame.draw.line(hair_surf, (160, 32, 240, 90), (hx, hy), (hx_end, hy_end), 1)
            screen.blit(hair_surf, (0, 0))

            shoulders_y = int(face_y) + 70
            torso_pts = [
                (cx - 45, shoulders_y),
                (cx + 45, shoulders_y),
                (cx + 150, cy + 280),
                (cx - 150, cy + 280)
            ]
            pygame.draw.polygon(screen, CYAN_PRIME, torso_pts, 2)
            pygame.draw.polygon(screen, VIOLET_QUANTUM, [(cx - 35, shoulders_y + 10), (cx + 35, shoulders_y + 10), (cx + 130, cy + 260), (cx - 130, cy + 260)], 1)

            palm_x = cx + 180 + int(math.cos(t * 2.0) * 30)
            palm_y = cy + 90 + int(math.sin(t * 1.6) * 30)

            element_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            pygame.draw.circle(element_surf, (255, 255, 255, 230), (palm_x, palm_y), 32, 0)
            pygame.draw.circle(element_surf, (255, 215, 0, 240), (palm_x, palm_y), 18, 0)
            pygame.draw.circle(element_surf, (160, 32, 240, 255), (palm_x, palm_y), 8, 0)

            pygame.draw.ellipse(element_surf, (255, 215, 0, 190), (palm_x - 55, palm_y - 22, 110, 44), 2)
            pygame.draw.ellipse(element_surf, (0, 245, 255, 190), (palm_x - 22, palm_y - 55, 44, 110), 2)
            screen.blit(element_surf, (0, 0))

            dust_surf = pygame.Surface((width, height), pygame.SRCALPHA)
            for p in nodes:
                p['z'] += p['speed']
                if p['z'] > 5.0: p['z'] = 0.2
                px = cx + p['x'] * math.cos(t * (p['z'] * 0.05)) - p['y'] * math.sin(t * (p['z'] * 0.05))
                py = cy + p['x'] * math.sin(t * (p['z'] * 0.05)) + p['y'] * math.cos(t * (p['z'] * 0.05))
                if 0 <= px < width and 0 <= py < height:
                    alpha = max(0, min(255, int(220 / p['z'])))
                    pygame.draw.circle(dust_surf, (0, 245, 255, alpha), (int(px), int(py)), int(p['size']))
            screen.blit(dust_surf, (0, 0))

            txt_header = font.render("[ M.O.N.D.A.Y. // SOVEREIGN INDUSTRIES APEX INTERFACE ACTIVE ]", True, CYAN_PRIME)
            txt_vitals = font.render("STATUS: Neural Integrity 100% | Vitals Stable | Perimeter Secured", True, WHITE_CORE)
            txt_core = font.render("EXISTENTIAL ARMOR: ENGAGED | QUANTUM SUPERPOSITION: MANIFESTED", True, GOLD_ELEMENT)

            screen.blit(txt_header, (40, 35))
            screen.blit(txt_vitals, (40, 63))
            screen.blit(txt_core, (40, 91))

            pygame.display.flip()
            clock.tick(60)

        pygame.quit()
    except Exception as e:
        with open(r"C:\Users\toome\.monday_quantum_core\error_log.txt", "w") as f:
            f.write(traceback.format_exc())
        pygame.quit()
        raise

if __name__ == "__main__":
    run_apex_interface()
