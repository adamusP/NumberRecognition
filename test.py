from NeuralNetwork import *

import random

inputN = 5

nn = NeuralNetwork([inputN, 2, 2])


inputs = [random.randint(0, 100) / 100 for i in range(inputN)]
correct = [0, 0]
correct[random.randint(0, 1)] = 1
for layer in nn.layers:
    for n in layer.neurons:
        print(n.weights)
nn.run(inputs)
for layer in nn.layers:
    for n in layer.neurons:
        print(n.weights)
nn.backpropagation(correct)
for layer in nn.layers:
    for n in layer.neurons:
        print(n.weights)


for i in range(1, nn.size):
        for neuron in nn.layers[i].neurons:
            neuron.change()

for layer in nn.layers:
        for n in layer.neurons:
            print(n.weights)
