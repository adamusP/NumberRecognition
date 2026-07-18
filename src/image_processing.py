from random import randint
#from mnist import MNIST
import numpy as np
from PIL import Image

def center_image(image):

    if image == empty(28):
        return image

    x_list = []
    y_list = []

    for i in range(len(image)):
        for j in range(len(image)):
            x_list.append(j * image[i][j])
            y_list.append(i * image[i][j])

    avg_x = round(sum(x_list) / sum(connect_lists(image)))
    avg_y = round(sum(y_list) / sum(connect_lists(image)))

    changed = empty(28)

    for i in range(len(image)):
        for j in range(len(image)):
            try:
                new_y = int(i + 14 - avg_y)
                new_x = int(j + 14 - avg_x)
                if new_x >= 0 and new_y >= 0:
                    changed[new_y][new_x] = image[i][j]
            except IndexError:
                continue

    return changed

def change_image(image):
    
    image = to_2D(image)

    image = scale_image(image)
    #image = rotate_image(image)
    image = offset_image(image)
    image = add_noise(image)
    
    return image

def scale_image(image):
    scale = randint(45, 115) / 100
    
    img = lists_to_img(image).resize((int(scale * 28), int(scale * 28)))

    if scale >= 1:
        n = int(14 * (scale - 1))
        img = img.crop((n, n, n + 28, n + 28))
    else:
        incase = 0 if img.size[0] % 2 == 0 else -1
        pad = 14 - int(img.size[0] / 2)
        img = add_margin(img, pad, pad, pad + incase, pad + incase, (0, 0, 0))

    return img_to_lists(img)

def rotate_image(image):
    max_angle = 30

    angle = randint(-max_angle, max_angle)

    img = lists_to_img(image).rotate(angle, Image.BILINEAR, expand = 0)

    return img_to_lists(img)

def offset_image(image):
    max_size = 3

    x_offset = randint(-max_size , max_size)
    y_offset = randint(-max_size , max_size)

    changed = [[0 for i in range(28)] for i in range(28)]

    for i in range(len(image)):
        for j in range(len(image)):
            try:
                if i + y_offset >= 0 and j + x_offset >= 0:
                    changed[i + y_offset][j + x_offset] = image[i][j]
            except IndexError:
                continue

    return changed

def add_noise(image):
    noise_prob = 0.01
    noise_str = 0.2
    
    for i in range(len(image)):
        for j in range(len(image)):
            if noise_prob * 100 > randint(0, 99):
                image[i][j] = randint(1, int(1000 * noise_str)) / 1000

    return image

def lists_to_img(lists):
    changed = [[(int(255 * a), int(255 * a), int(255 * a), 255) for a in line] for line in lists]
    x = np.asarray(changed, dtype = np.uint8)
    return Image.fromarray(x)

def img_to_lists(img):
    img = np.asarray(img).tolist()
    img = [[a[0] / 255 for a in line] for line in img]
    return img

def add_margin(pil_img, top, right, bottom, left, color):
    width, height = pil_img.size
    new_width = width + right + left
    new_height = height + top + bottom
    result = Image.new(pil_img.mode, (new_width, new_height), color)
    result.paste(pil_img, (left, top))
    return result

def connect_lists(lists):
    final_list = []
    for l in lists:
        final_list += l
    return final_list

def to_2D(x):
    return [x[28 * i: 28 * (i + 1)] for i in range(28)]

def empty(n):
    return [[0 for i in range(n)] for j in range(n)]
