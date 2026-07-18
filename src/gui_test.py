import argparse
import tkinter as tk
from json import load
from pathlib import Path
from random import choice
from mnist import MNIST

from image_processing import *
from NeuralNetwork import *
from creating_signs import *

ROOT_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT_DIR / "models" / "networkData.json"
DATABASE_DIR = ROOT_DIR / "database"

class Application:
    def __init__(self, mode):

        with open(MODEL_PATH, "r") as file:
            data = load(file)[mode]
        
        self.nn = NeuralNetwork(list(range(10)) if mode == "digits" else ["+", "-", "*", "/", "(", ")"])
        self.nn.set_up([len(a) for a in data], data)

        self.images = MNIST(str(DATABASE_DIR)).load_testing()[0]
        self.signs = [connect_lists(a) for a in create_signs(400)]

        self.drawing = False
        self.erasing = False
        self.running = True
        self.drawing_mode = 2
        self.current = []
        self.mode = mode

    def start(self):

        self.set_up_canvas()
        self.clear()

        n = 0
    
        while self.running:
            n += 1
            if n % 5 == 0:
                self.run()
            if n == 300:
                n = 0
            window.update()

    def set_up_canvas(self):

        self.tile_size = int(size / 30)

        self.c = tk.Canvas(window, highlightthickness=3, highlightbackground="black", bg = "white", 
                                   width = self.tile_size * 28, height = self.tile_size * 28)
        self.c.place(relx = 0.5, rely = 0.52, anchor = "center")

        self.label = tk.Label(window, text = "", font = ("Arial " + str(int(size / 25))), bg = "lightgrey", pady = 0)
        self.label.place(relx = 0.5, rely = 0.04, anchor = "center")

        self.c.bind("<ButtonPress-1>", self.draw_toggle)
        self.c.bind("<ButtonRelease-1>", self.draw_toggle)
        self.c.bind("<ButtonPress-3>", self.erase_toggle)
        self.c.bind("<ButtonRelease-3>", self.erase_toggle)
        self.c.bind("<Motion>", self.draw)

        window.bind("t", self.toggle_mode)
        window.bind("c", self.clear)
        window.bind("x", self.show_image)
        window.bind("z", self.show_normal_image)
        window.bind("a", self.center)
        window.bind("<Escape>", self.end)

    def draw_toggle(self, event):
        self.drawing = not self.drawing

    def erase_toggle(self, event):
        self.erasing = not self.erasing

    def toggle_mode(self, event):
        self.drawing_mode = int(not bool(self.drawing_mode - 1)) + 1

    def end(self, event):
        self.running = False

    def draw(self, event):
        if 0 < event.x < 28 * self.tile_size > event.y > 0:
            k = int(event.y / self.tile_size)
            l = int(event.x / self.tile_size)
        
            if self.drawing:
                if self.current != [k, l]:
                    self.current = [k, l]

                    if self.drawing_mode == 1:
                        self.draw_pixel(k, l, "black")
                        self.picture[k][l] = 1

                    elif self.drawing_mode == 2:
                        self.anti_aliasing(k, l)

            elif self.erasing:
                self.draw_pixel(k, l, "white")
                self.picture[k][l] = 0

    def draw_pixel(self, k, l, color):
        self.c.create_rectangle(self.tile_size * l, self.tile_size * k,
                                self.tile_size * (l + 1), self.tile_size * (k + 1), 
                                fill = color, outline = color)

    def anti_aliasing(self, k, l):
        possible = [None, None]

        for i in range(2):
            if [k, l][i] == 0:
                possible[i] = [1, 0]
            elif [k, l][i] == 27:
                possible[i] = [-1, 0]
            else:
                possible[i] = [1, -1, 0]

        for xx in possible[1]:
            for yy in possible[0]:
                number = int(255 - self.picture[yy + k][xx + l] * 255 - (150 - 75 * (xx ** 2 + yy ** 2)))
                number = 0 if number < 0 else number
                color = int_color_to_hex(number)
                self.draw_pixel(yy + k, xx + l, color)
                self.picture[yy + k][xx + l] = 1 - number / 255
            
    def clear(self, *event):
        self.picture = [[0 for i in range(28)] for i in range(28)]
        self.c.delete("all")

    def run(self):
        self.nn.run(connect_lists(center_image(self.picture)))

        txt = ""
        for i in range(3):
            indx = self.nn.answer(i)
            prc = round(self.nn.layers[-1].neurons[indx].value * 100, 1)
            txt += str(self.nn.answers[indx]) + "(" + str(prc) + "%), "
        self.label["text"] = txt[:-2]

    def show_image(self, event):
        self.clear()

        img = change_image([a / 255 for a in choice(self.images)]) \
            if self.mode == "digits" else to_2D(choice(self.signs))

        for i in range(len(img)):
            for j in range(len(img)):
                color = int_color_to_hex(int(255 - img[i][j] * 255))
                self.draw_pixel(i, j, color)
                self.picture[i][j] = img[i][j]

    def show_normal_image(self, event):
        self.clear()

        img = [a / 255 for a in choice(self.images)] \
            if self.mode == "digits" else choice(self.signs)

        img = to_2D(img)

        for i in range(len(img)):
            for j in range(len(img)):
                color = int_color_to_hex(int(255 - img[i][j] * 255))
                self.draw_pixel(i, j, color)
                self.picture[i][j] = img[i][j]
        
    def center(self, event):
        self.c.delete("all")
        self.picture = center_image(self.picture)
        
        for i in range(len(self.picture)):
            for j in range(len(self.picture)):
                color = int_color_to_hex(int(255 - self.picture[i][j] * 255))
                self.draw_pixel(i, j, color)


def int_color_to_hex(n):
    rgb = (n, n, n)
    return "#%02x%02x%02x" % rgb

if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["digits", "signs"], default="digits")
    args = parser.parse_args()

    size = 600

    window = tk.Tk()
    window.title("Digit/Sign Recognition - " + args.mode)
    window.geometry(str(size) + "x" + str(int(size * 32 / 30)))
    window.resizable(0, 0)
    window.configure(bg = "lightgrey")

    app = Application(args.mode)
    app.start()
