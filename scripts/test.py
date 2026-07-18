from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT_DIR / "src"))

from NeuralNetwork import NeuralNetwork
from solving import evaluate_expression


def test_network_smoke():
    nn = NeuralNetwork([0, 1])
    nn.set_up([2, 3, 2], None)
    nn.run([0.25, 0.75])

    assert len(nn.layers[-1].neurons) == 2
    assert nn.answer(0) in [0, 1]


def test_expression_evaluator():
    assert evaluate_expression("2+3*4") == 14
    assert evaluate_expression("(8-2)/3") == 2


def test_expression_rejects_code():
    try:
        evaluate_expression("__import__('os').system('dir')")
    except ValueError:
        return

    raise AssertionError("Unsafe expression was not rejected")


if __name__ == "__main__":
    test_network_smoke()
    test_expression_evaluator()
    test_expression_rejects_code()
    print("Smoke tests passed.")
