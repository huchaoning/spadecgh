import sys
import tkinter as tk

from PIL import Image, ImageTk


def _enable_notebook_events():
    ipython = sys.modules.get('IPython')
    shell = ipython.get_ipython() if ipython else None

    if getattr(shell, "kernel", None) is None:
        return

    shell.enable_gui("tk")


class EasySLM:
    def __init__(self, width, height, x=100, y=100):
        _enable_notebook_events()
        self.root = tk.Tk()
        self.root.overrideredirect(True)
        self.root.geometry(f'{width}x{height}{x:+d}{y:+d}')

        self.canvas = tk.Canvas(self.root, bd=0, highlightthickness=0)
        self.canvas.pack(fill='both', expand=True)
        self.item = self.canvas.create_image(0, 0, anchor='nw')

    def load(self, cgh):
        self.photo = ImageTk.PhotoImage(Image.fromarray(cgh), master=self.root)
        self.canvas.itemconfigure(self.item, image=self.photo)
        self.root.update()

    def exit(self):
        self.root.destroy()
