from random import randint
from math import e

class NeuralNetwork:
    def __init__(self, answers):
        self.speed = 6
        self.answers = answers

    def set_up(self, sizes, data):
        self.size = len(sizes)
        self.layers = [Layer(size) for size in sizes]

        if data:
            for c, layer in enumerate(self.layers):
                for d, neuron in enumerate(layer.neurons):
                    neuron.weights, neuron.bias = data[c][d]
        else:
            self.generate_data()

    def generate_data(self):
        for i in range(1, self.size):
            for neuron in self.layers[i].neurons:
                neuron.weights = [randint(-100, 100) / 100 for i in range(self.layers[i - 1].size)]
                neuron.w_changes = [[] for i in range(len(neuron.weights))]
                neuron.bias = randint(-10, 10) / 10

    def run(self, input):
        for i in range(len(input)):
            self.layers[0].neurons[i].value = input[i]
        for c, layer in enumerate(self.layers[1:]):
            for neuron in layer.neurons:
                neuron.get_value(self.layers[c].neurons)
                neuron.wish_change = 0

    def backpropagation(self, correct):
        for c, layer in enumerate(self.layers[-1:0:-1]):
            for d, neuron in enumerate(layer.neurons):
                der = self.speed * (neuron.value - correct[d]) if c == 0 else neuron.wish_change
                x = dersigmoid(neuron.z) * der

                neuron.b_changes.append(x)
                for e, w_change in enumerate(neuron.w_changes):
                    w_change.append(self.layers[- c - 2].neurons[e].value * x)
                for f, neu in enumerate(self.layers[- c - 2].neurons):
                    neu.wish_change += neuron.weights[f] * x

    def cost_function(self, correct):
        return sum([(self.layers[-1].neurons[i].value - correct[i]) ** 2 for i in range(self.layers[-1].size)])
        
    def answer(self, rank):
        order = [neuron.value for neuron in self.layers[-1].neurons]
        for i in range(rank):
            order[find_biggest(order)] = 0
        return find_biggest(order)

class Layer:
    def __init__(self, size):
        self.size = size
        self.neurons = [Neuron() for i in range(size)]

class Neuron:
    def __init__(self):
        self.value = 0
        self.wish_change = 0
        self.weights = []
        self.w_changes = []
        self.bias = 0
        self.b_changes = []
        self.z = 0
    
    def get_value(self, previous):
        self.z = sum([self.weights[i] * previous[i].value for i in range(len(previous))]) + self.bias
        self.value = sigmoid(self.z)

    def change(self):
        rate = 1
        for i in range(len(self.weights)):
            self.weights[i] -= rate * sum(self.w_changes[i]) / len(self.w_changes[i])
            self.w_changes[i] = []
            
        self.bias -= rate * sum(self.b_changes) / len(self.b_changes)
        self.b_changes = []
        

def sigmoid(x):
    return 1 / (1 + pow(e, -x))

def dersigmoid(x):
    return pow(e, x) / ((1 + pow(e, x)) ** 2)

def find_biggest(inp):
    max_index = 0
    for c, item in enumerate(inp):
        if item >= inp[max_index]:
            max_index = c
    return max_index