"""Shared canvas (Task 1 owner). The ONLY place pixels are written.
Convention: (0,0) is bottom-left, y increases upwards. Flipped only when saving/showing.
Pillow is used only to create the image buffer and save it."""
from PIL import Image

WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED = (220, 30, 30)
GREEN = (30, 160, 60)
BLUE = (30, 70, 220)
GREY = (150, 150, 150)


class Canvas:
    def __init__(self, width, height, background=WHITE):
        self.width, self.height = width, height
        self._img = Image.new("RGB", (width, height), background)

    def set_pixel(self, x, y, colour=BLACK):
        x, y = int(x), int(y)
        if 0 <= x < self.width and 0 <= y < self.height:
            self._img.putpixel((x, self.height - 1 - y), colour)  # y-up -> image rows

    def get_pixel(self, x, y):
        if 0 <= x < self.width and 0 <= y < self.height:
            return self._img.getpixel((x, self.height - 1 - y))
        return None

    def save(self, path):
        import os
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        self._img.save(path)

    def show(self, title="Canvas"):
        """Display with Tkinter (display only)."""
        import tkinter as tk
        from PIL import ImageTk
        root = tk.Tk(); root.title(title)
        photo = ImageTk.PhotoImage(self._img)
        tk.Label(root, image=photo).pack()
        root.mainloop()
