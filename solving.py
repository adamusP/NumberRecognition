import ast
import operator

from image_processing import *
from NeuralNetwork import *


OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}

def get_answer(image_d, image_s, nn_d, nn_s):

    digits = analyze(image_d, nn_d)
    signs = analyze(image_s, nn_s)
    chars = digits + signs
    chars = sorted(chars, key = lambda x: x[1])
    chars = [a[0] for a in chars]
    
    if not chars:
        return "", ""

    txt = ""

    for char in chars:
        txt += str(char)

    try:
        answer = evaluate_expression(txt)
    except (SyntaxError, ValueError, TypeError):
        return "Syntax error", txt
    except ZeroDivisionError:
        return "Division by zero", txt
 
    return (str(round(answer, 2)), txt) if type(answer) == float and is_not_whole(answer) else (str(int(answer)), txt)


def evaluate_expression(expression):
    parsed = ast.parse(expression, mode="eval")
    return evaluate_node(parsed.body)


def evaluate_node(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return node.value

    if isinstance(node, ast.BinOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate_node(node.left), evaluate_node(node.right))

    if isinstance(node, ast.UnaryOp) and type(node.op) in OPERATORS:
        return OPERATORS[type(node.op)](evaluate_node(node.operand))

    raise ValueError("Unsupported expression")

def analyze(image, nn):

    chars = []
    in_number = False

    for x in range(len(image[0])):
        if any([image[i][x] > 0 for i in range(28)]):

            if not in_number:
                char = empty(28)
                start_x = x
                in_number = True
            
            if x - start_x <= 27:
                for i in range(28):
                    char[i][x - start_x] = image[i][x]

        else:
            if in_number:
                nn.run(connect_lists(center_image(char)))
                chars.append([nn.answers[nn.answer(0)], start_x])
                start_x = 0
                char = None
                in_number = False
            
    if in_number:
        nn.run(connect_lists(center_image(char)))
        chars.append([nn.answers[nn.answer(0)], start_x])

    return chars

def is_not_whole(n):
    return not round(n) - n == 0
