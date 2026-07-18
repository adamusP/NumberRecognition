# Handwritten Problem Solver

A Tkinter app that recognizes handwritten digits and arithmetic signs, then evaluates the expression. The neural network, training loop, image augmentation, and simple expression segmentation are implemented from scratch in Python.

## Features

- Draw digits with the left mouse button.
- Draw operators with the right mouse button.
- Supports `+`, `-`, `*`, `/`, `(`, and `)`.
- Uses MNIST data for digit training and generated samples for arithmetic signs.
- Includes saved model weights in `models/networkData.json`.

## Setup

Install Python 3.10+ and the dependencies:

```powershell
pip install -r requirements.txt
```

Try arithmetic recognition:

```powershell
python src/gui.py
```

Try digit recognition:

```powershell
python src/gui_test.py
```

Evaluate the saved model:

```powershell
python scripts/evaluate.py --mode digits
python scripts/evaluate.py --mode signs
```

Retrain the model:

```powershell
python scripts/training.py --mode digits
python scripts/training.py --mode signs
```

Run smoke tests:

```powershell
python scripts/test.py
```

## Controls

- Left mouse button: draw digits
- Right mouse button: draw signs
- Ctrl + left mouse button: erase
- `C`: clear canvas
- `T`: toggle drawing mode
- Left/right arrows: move across a longer expression
- `H`: help
- `Esc`: exit

## Project Structure

- `src/NeuralNetwork.py`: from-scratch feed-forward neural network and backpropagation
- `src/image_processing.py`: centering, scaling, offsets, noise, and image conversion
- `src/creating_signs.py`: synthetic arithmetic sign generation
- `src/solving.py`: character segmentation and safe arithmetic expression evaluation
- `src/gui.py`: full arithmetic expression drawing UI
- `src/gui_test.py`: single digit/sign classifier UI
- `scripts/training.py`: MNIST/sign training and model saving
- `scripts/evaluate.py`: saved model accuracy check
- `scripts/test.py`: smoke tests
- `models/networkData.json`: saved model weights

## Notes

The committed `database/` folder contains the MNIST IDX files, and `models/networkData.json` contains trained weights. For a public portfolio repository, consider adding screenshots or a short demo GIF so visitors can understand the result without running the app.
