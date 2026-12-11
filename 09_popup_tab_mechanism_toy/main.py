import tkinter as tk

class PopUpMechanismApp:
    def __init__(self, root):
        self.root = root
        self.root.title("09. Pop-Up Tab Mechanism Toy")
        self.root.geometry("450x420")

        self.angle = 45 # Card opening angle (0 to 90)

        ctrl = tk.Frame(root)
        ctrl.pack(pady=10)

        tk.Label(ctrl, text="Card Open Angle:").pack(side=tk.LEFT, padx=5)
        self.slider = tk.Scale(ctrl, from_=0, to=90, orient=tk.HORIZONTAL, command=self.update_angle)
        self.slider.set(self.angle)
        self.slider.pack(side=tk.LEFT)

        self.canvas = tk.Canvas(root, width=400, height=300, bg="#f9f9f9")
        self.canvas.pack(pady=10)
        self.draw()

    def update_angle(self, val):
        self.angle = int(val)
        self.draw()

    def draw(self):
        self.canvas.delete("all")
        cx, cy = 200, 220
        
        # Base Card (Horizontal)
        self.canvas.create_line(cx - 120, cy, cx + 120, cy, width=4, fill="#555")
        
        # Opening Back Cover
        import math
        rad = math.radians(self.angle)
        bx = cx - 120 * math.cos(rad)
        by = cy - 120 * math.sin(rad)
        self.canvas.create_line(cx, cy, bx, by, width=4, fill="#333")
        
        # Pop-Up Tab Mechanism Rising
        tab_h = 50 * math.sin(rad)
        tab_w = 40 * math.cos(rad)
        
        # Tab Polygon
        p1 = (cx - 20, cy)
        p2 = (cx - 20 - tab_w, cy - tab_h)
        p3 = (cx + 20 - tab_w, cy - tab_h)
        p4 = (cx + 20, cy)
        
        self.canvas.create_polygon(p1, p2, p3, p4, fill="#FF5722", outline="black")
        self.canvas.create_text(cx - tab_w, cy - tab_h - 15, text="POP-UP TAB", font=("Arial", 9, "bold"), fill="#D84315")

if __name__ == "__main__":
    root = tk.Tk()
    app = PopUpMechanismApp(root)
    root.mainloop()
