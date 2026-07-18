import argparse
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
MODEL_PATH = ROOT_DIR / "models" / "networkData.json"
DATABASE_DIR = ROOT_DIR / "database"

sys.path.insert(0, str(SRC_DIR))

from mnist import MNIST
from random import shuffle
from time import time
from json import dumps, load

from image_processing import *
from NeuralNetwork import *
from creating_signs import *


class Training:
    def __init__(self, mode, bs, new_sample_size, network, sample_limit=None):

        self.mode = mode
        self.batchsize = bs
        self.network = network
        self.sample_limit = sample_limit

        if self.mode == "digits":
            self.images, self.labels = MNIST(str(DATABASE_DIR)).load_training()
            self.images = [[a / 255 for a in image] for image in self.images]
            self.samples = [Sample(self.images[i], self.labels[i], self.network) for i in range(len(self.labels))]
            if self.sample_limit:
                self.samples = self.samples[:self.sample_limit]
            self.samples += add_samples(self.samples, new_sample_size)

        elif self.mode == "signs":
            self.images = create_signs(self.sample_limit or 40000)
            self.images = [connect_lists(a) for a in self.images]
            self.labels = [i % 6 for i in range(len(self.images))]
            self.samples = [Sample(self.images[i], self.labels[i], self.network) for i in range(len(self.labels))]
        
        shuffle(self.samples)

        self.batches = [Batch(self.samples[i * self.batchsize : (i + 1) * self.batchsize], self.network) for i in range(int(len(self.samples) / self.batchsize))]

        self.samples, self.images, self.labels = None, None, None

    def run(self):
        times = []
        for c, batch in enumerate(self.batches):
            start = time()
            batch.run()
            if c % 18 == 0:
                times.append((time() - start))
                print("Training, remaining time: " + convert_time((len(self.batches) - c) * sum(times) / len(times)))


class Batch:
    def __init__(self, samples, network):
        self.samples = samples
        self.network = network
 
    def run(self):
        costs = []
        for sample in self.samples:
            sample.run()
            costs.append(sample.cost)
        for i in range(1, self.network.size):
            for neuron in self.network.layers[i].neurons:
                neuron.change()
        print(sum(costs) / len(costs))

class Sample:
    def __init__(self, image, label, network):
        self.image = image
        self.label = label
        self.network = network
        self.cost = 0

    def run(self):
        correct = [0 for i in range(self.network.layers[-1].size)]
        correct[self.label] = 1

        self.network.run(self.image)
        self.network.backpropagation(correct)
        self.cost = self.network.cost_function(correct)

def convert_time(s):
    hr = int(s / 3600)
    s -= hr * 3600
    mi = int(s / 60)
    s -= mi * 60
    return(str(hr) + " hours, " + str(mi) + " minutes, " + str(int(s)) + " seconds")

def add_samples(samples, size):
    new = []

    for c, sample in enumerate(samples):
        if c % 1000 == 0:
            print(c / len(samples) * 100, "%")
        for i in range(size):
            new_image = connect_lists(change_image(sample.image))
            new_sample = Sample(new_image, sample.label, sample.network)
            new.append(new_sample)

    return new

def testing(mode, network):

    if mode == "digits":
        images, labels = MNIST(str(DATABASE_DIR)).load_testing()
    else:
        images = create_signs(2000)
        labels = [i % 6 for i in range(len(images))]

    samples = [Sample(images[i], labels[i], network) for i in range(len(labels))]

    right_answers = 0
    for sample in samples:
        if mode == "digits":
            image = [a / 255 for a in sample.image]
            image = to_2D(image) 
            image = connect_lists(center_image(image))
        else:
            image = connect_lists(center_image(sample.image))
    
        network.run(image)
        right_answers += int(sample.label == network.answer(0))

    print("Testing complete. Success rate: " + str(round(100 * right_answers / len(samples), 2)) + " %")

def saving(mode, network, output_path):

    with open(MODEL_PATH, "r") as file:
        data = load(file)

    data[mode] = [[[neuron.weights, neuron.bias] for neuron in layer.neurons] for layer in network.layers]
    jsonData = dumps(data)

    output_path.parent.mkdir(parents=True, exist_ok=True)
    with open(output_path, "w") as file:
        file.write(jsonData)


def create_network(mode):
    if mode == "digits":
        network = NeuralNetwork(list(range(10)))
        network.set_up([28 ** 2, 75, 75, 10], None)
        return network

    if mode == "signs":
        network = NeuralNetwork(["+", "-", "*", "/", "(", ")"])
        network.set_up([28 ** 2, 75, 75, 6], None)
        return network

    raise ValueError("Unknown training mode: " + mode)


if __name__ == '__main__':

    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["digits", "signs"], default="digits")
    parser.add_argument("--batch-size", type=int, default=100)
    parser.add_argument("--new-sample-size", type=int, default=4)
    parser.add_argument("--sample-limit", type=int)
    parser.add_argument("--output", type=Path, default=MODEL_PATH)
    parser.add_argument("--skip-test", action="store_true")
    args = parser.parse_args()

    m = args.mode

    nn = create_network(m)

    print("Loading...")

    t = Training(m, args.batch_size, args.new_sample_size, nn, args.sample_limit)
    t.run()
    t = None

    if not args.skip_test:
        print("Training complete.\nTesting...")
        testing(m, nn)

    saving(m, nn, args.output)
    print("Saved to " + str(args.output))
