import argparse
from json import load
from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
SRC_DIR = ROOT_DIR / "src"
MODEL_PATH = ROOT_DIR / "models" / "networkData.json"

sys.path.insert(0, str(SRC_DIR))

from NeuralNetwork import NeuralNetwork
from training import testing


def load_network(mode):
    with open(MODEL_PATH, "r") as file:
        data = load(file)[mode]

    answers = list(range(10)) if mode == "digits" else ["+", "-", "*", "/", "(", ")"]
    network = NeuralNetwork(answers)
    network.set_up([len(a) for a in data], data)
    return network


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["digits", "signs"], default="digits")
    args = parser.parse_args()

    testing(args.mode, load_network(args.mode))
