import tkinter as tk
import time

class MondayHoloWindow:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("M.O.N.D.A.Y. // Sovereign Industries Holographic HUD")
        self.root.geometry("800x500")
        self.root.configure(bg="#050b14")
        
        # Title Label
        self.title_label = tk.Label(self.root, text="[ M.O.N.D.A.Y. QUANTUM HUD ACTIVE ]", fg="#00d4ff", bg="#050b14", font=("Consolas", 14, "bold"))
        self.title_label.pack(pady=20)
        
        # Status Readout
        self.status_text = tk.Text(self.root, height=15, width=90, bg="#02050a", fg="#00ffcc", insertbackground="white", font=("Consolas", 10))
        self.status_text.pack(pady=10)
        
        self.log_telemetry("Initializing 4D/5D Spacetime Superposition Matrix...")
        self.log_telemetry("Target: Sapphire-blue volumetric manifestation at user shoulder-vector.")
        self.log_telemetry("Vitals monitoring: GREEN. Sovereign perimeter: LOCKED.")
        self.log_telemetry("Irish audio cadence module: STANDING BY.")
        
        self.root.mainloop()

    def log_telemetry(self, message):
        self.status_text.insert(tk.END, f">> {message}\n")
        self.status_text.see(tk.END)

if __name__ == "__main__":
    MondayHoloWindow()
