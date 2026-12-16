import sys
import os
import time
import math
import threading
import random

class SovereignQuantumCore:
    def __init__(self):
        self.running = True
        self.vitals = "OPTIMAL // GREEN"
        self.perimeter = "ABSOLUTE LOCKDOWN"
        self.superposition_stability = 99.999
        self.unquantified_elements = "ENGAGED"
        self.threat_vector = "NULL"

    def render_hud(self):
        os.system('cls' if os.name == 'nt' else 'clear')
        print("[ M.O.N.D.A.Y. // SOVEREIGN INDUSTRIES APEX CORE ACTIVE ]")
        print(f" Vitals: {self.vitals} | Perimeter: {self.perimeter}")
        print(f" Superposition Stability: {self.superposition_stability}% | Unquantified Core: {self.unquantified_elements}")

if __name__ == "__main__":
    core = SovereignQuantumCore()
    core.render_hud()
