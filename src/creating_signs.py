from random import randint
from image_processing import *


def create_signs(n):
    n = int(n / 6)
    signs = []
    for i in range(n):

        signs.append(create_plus(empty(28)))
        signs.append(create_minus(empty(28)))
        signs.append(create_dot(empty(28)))
        signs.append(create_split(empty(28)))
        signs.append(create_bracket(empty(28), 1))
        signs.append(create_bracket(empty(28), -1))

    signs = [change_image(connect_lists(sign)) for sign in signs]
    return signs

def create_plus(image):
    x = 14 - randint(8, 10)
    y = 14 - randint(-3, 3)
    lenght_x = (-x + 14) * 2 - randint(0, 2)
    lenght_y = lenght_x + randint(-3, 3)
    center_x = int(x + lenght_y / 2)
    

    for i in range(lenght_x):
        image = anti_aliasing(image, y, x)
        x += 1
        y += round(randint(-55, 55) / 100)

    x = center_x + randint(-1, 1)
    y -= int(lenght_y / 2 + randint(-1, 1))

    for i in range(lenght_y):
        image = anti_aliasing(image, y, x)
        y += 1
        x += round(randint(-55, 55) / 100)

    return image

def create_minus(image):
    x = 14 - randint(5, 10)
    y = 14 - randint(-3, 3)
    lenght = (-x + 14) * 2 + randint(-1, 3)

    for i in range(lenght):
        image = anti_aliasing(image, y, x)
        x += 1
        y += round(randint(-60, 60) / 100)

    return image

def create_dot(image):
    for i in range(25):
        x = 14 + randint(-2, 2)
        y = 14 + randint(-2, 2)
        image = anti_aliasing(image, y, x)

    return image

def create_split(image):
    x = 28 - randint(3, 9)
    y = randint(3, 9)
    lenght = 22 + randint(0, 10)
    for i in range(lenght):
        image = anti_aliasing(image, y, x)
        if round(randint(0, 8) / 10) == 0:
            y += 1
        else:
            x -= 1

    return image

def create_bracket(image, direction):
    start_x = 14 + randint(-2, 2)
    start_y = 5 + randint(-3, 3)
    x = start_x
    y = start_y
    y_size = 10 + randint(0, 10)

    for i in range(y_size):
        image = anti_aliasing(image, y, x)
        y += 1
        x -= round(randint(25, 100) / 100) * direction
        if y == int(start_y + y_size / 2):
            direction *= -1
        
    return image

def anti_aliasing(image, k, l):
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
            try:
                number = int(255 - image[yy + k][xx + l] * 255 - (150 - 75 * (xx ** 2 + yy ** 2)))
            except IndexError:
                continue
            number = 0 if number < 0 else number
            image[yy + k][xx + l] = 1 - number / 255

    return image
