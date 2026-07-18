import tkinter as tk
from json import load
from pathlib import Path

from image_processing import *
from NeuralNetwork import *
from solving import *

ROOT_DIR = Path(__file__).resolve().parent.parent
MODEL_PATH = ROOT_DIR / "models" / "networkData.json"
HELP_PATH = Path(__file__).resolve().parent / "help.txt"

#import os
#print("Current Working Directory:", os.getcwd())

class Application:
    def __init__(self):

        with open(MODEL_PATH, "r") as file:
            data = load(file)
        
        self.nn_d = NeuralNetwork(list(range(10)))
        self.nn_d.set_up([len(a) for a in data["digits"]], data["digits"])

        self.nn_s = NeuralNetwork(["+", "-", "*", "/", "(", ")"])
        self.nn_s.set_up([len(a) for a in data["signs"]], data["signs"])

        self.drawing_mode = 2
        self.running = True
        self.drawing_type = 0
        self.current = []

        self.moving = 0

    def start(self):

        self.set_up_canvas()
        self.clear()

        n = 0
    
        while self.running:
            #n += 1

            #if n % 5 == 0:

            self.run()
            window.update()

    def set_up_canvas(self):

        self.tile_size = int(h / 35)

        self.lenght = int(w / self.tile_size) - 2

        self.c = tk.Canvas(window, highlightthickness = 3, highlightbackground = "black", bg = "white", 
                                   width = self.tile_size * self.lenght  , height = self.tile_size * 28)
        self.c.place(relx = 0.5, rely = 0.56, anchor = "center")

        self.label = tk.Label(window, text = "", font = ("Arial " + str(int(h / 10))), bg = "lightgrey", pady = 0)
        self.label.place(relx = 0.5, rely = 0.07, anchor = "center")

        self.label2 = tk.Label(window, text = "", font = ("Arial " + str(int(h / 18))), bg = "lightgrey", pady = 0)
        self.label2.place(x = int((w - self.lenght * self.tile_size) / 2), rely = 0.09, anchor = "w")

        tk.Label(window, text = "Press H for help", font = ("Arial " + str(int(h / 18))), 
        bg = "lightgrey", pady = 0).place(x = int((w + self.lenght * self.tile_size) / 2), rely = 0.09, anchor = "e")

        self.c.bind("<ButtonPress-1>", self.draw_digits_toggle)
        self.c.bind("<ButtonRelease-1>", self.draw_digits_toggle)
        self.c.bind("<ButtonPress-3>", self.draw_signs_toggle)
        self.c.bind("<ButtonRelease-3>", self.draw_signs_toggle)
        self.c.bind("<Control-ButtonPress-1>", self.erase_toggle)
        self.c.bind("<Control-ButtonRelease-1>", self.erase_toggle)
        self.c.bind("<Motion>", self.draw)

        window.bind("t", self.toggle_mode)
        window.bind("c", self.clear)
        window.bind("h", self.show_help_window)
        window.bind("<Left>", self.move_left)
        window.bind("<Right>", self.move_right)
        window.bind("<Escape>", self.end)

    def show_help_window(self, event):
        win = tk.Tk()
        win.title("Help")
        win.geometry("500x500")
        win.resizable(0, 0)
        win.configure(bg = "lightgrey")

        with open(HELP_PATH, "r", encoding="utf-8") as file:
            tk.Label(win, text = file.read(), font = ("Arial 12"), 
            bg = "lightgrey").place(relx = 0.5, rely = 0.5, anchor = "center")

    def draw_digits_toggle(self, event):
        self.drawing_type = 1 if self.drawing_type != 1 else 0

    def draw_signs_toggle(self, event):
        self.drawing_type = 2 if self.drawing_type != 2 else 0

    def erase_toggle(self, event):
        self.drawing_type = 3 if self.drawing_type != 3 else 0

    def toggle_mode(self, event):
        self.drawing_mode = 1 if self.drawing_mode == 2 else 2

    def end(self, event):
        self.running = False

    def move_right(self, event):
        self.moved += 1
        if len(self.picture_d[0]) - self.lenght < self.moved:
            for i in range(28):
                self.picture_d[i].append(0)
                self.picture_s[i].append(0)

        self.change()

    def move_left(self, event):
        if self.moved > 0:
            self.moved -= 1
            self.change()

    def change(self):
        self.c.delete("all")
        for i in range(28):
            for j in range(self.lenght):
                number = int(255 - 255 * self.picture_d[i][j + self.moved])
                color = "#%02x%02x%02x" % (255, number, number)
                if number == 255:
                    number = int(255 - 255 * self.picture_s[i][j + self.moved])
                    color = "#%02x%02x%02x" % (number, number, 255)
                if number != 255:
                    self.draw_pixel(i, j, color)

    def draw(self, event):
        if 0 < event.x < self.lenght * self.tile_size and 28 * self.tile_size > event.y > 0:
            
            k = int(event.y / self.tile_size)
            l = int(event.x / self.tile_size)

            if self.drawing_type == 1:
                if self.current != [k, l]:
                    self.current = [k, l]

                    if self.drawing_mode == 1:
                        self.draw_pixel(k, l, "red")
                        self.picture_d[k][l + self.moved] = 1

                    elif self.drawing_mode == 2:
                        self.anti_aliasing(k, l)

            elif self.drawing_type == 2:
                if self.current != [k, l]:
                    self.current = [k, l]

                    if self.drawing_mode == 1:
                        self.draw_pixel(k, l, "blue")
                        self.picture_s[k][l + self.moved] = 1

                    elif self.drawing_mode == 2:
                        self.anti_aliasing(k, l)

            elif self.drawing_type == 3:
                self.draw_pixel(k, l, "white")
                self.picture_d[k][l + self.moved] = 0
                self.picture_s[k][l + self.moved] = 0

    def draw_pixel(self, k, l, color):
        self.c.create_rectangle(self.tile_size * l, self.tile_size * k,
                                self.tile_size * (l + 1), self.tile_size * (k + 1), 
                                fill = color, outline = color)

    def anti_aliasing(self, k, l):
        possible = [None, None]

        for i in range(2):
            if [k, l][i] == 0:
                possible[i] = [1, 0]
            elif [k, l][i] == [27, self.lenght - 1][i]:
                possible[i] = [-1, 0]
            else:
                possible[i] = [1, -1, 0]

        for xx in possible[1]:
            for yy in possible[0]:
                if self.drawing_type == 1:
                    number = int(255 - self.picture_d[yy + k][xx + l + self.moved] * 255 - (150 - 75 * (xx ** 2 + yy ** 2)))
                    number = 0 if number < 0 else number
                    color = "#%02x%02x%02x" % (255, number, number)
                    self.picture_d[yy + k][xx + l + self.moved] = 1 - number / 255
                elif self.drawing_type == 2:
                    number = int(255 - self.picture_s[yy + k][xx + l + self.moved] * 255 - (150 - 75 * (xx ** 2 + yy ** 2)))
                    number = 0 if number < 0 else number
                    color = "#%02x%02x%02x" % (number, number, 255)
                    self.picture_s[yy + k][xx + l + self.moved] = 1 - number / 255

                self.draw_pixel(yy + k, xx + l, color)
            
    def clear(self, *event):
        self.picture_d = [[0 for i in range(self.lenght)] for i in range(28)]
        self.picture_s = [[0 for i in range(self.lenght)] for i in range(28)]
        self.c.delete("all")
        self.moved = 0

    def run(self):
        answer = get_answer(self.picture_d, self.picture_s, self.nn_d, self.nn_s)
        self.label["text"], self.label2["text"] = answer

if __name__ == '__main__':

    w = 900
    h = 400

    window = tk.Tk()
    window.title("Hand Written Problem Solver")
    window.geometry(str(w) + "x" + str(h))
    window.resizable(0, 0)
    window.configure(bg = "lightgrey")


    app = Application()
    app.start()
