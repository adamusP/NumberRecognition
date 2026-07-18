# Handwritten Problem Solver

A Tkinter app that recognizes handwritten digits and arithmetic signs, then evaluates the expression. The neural network, training loop, image augmentation, and simple expression segmentation are implemented from scratch in Python.

## Features

- Draw digits with the left mouse button.
- Draw operators with the right mouse button.
- Supports `+`, `-`, `*`, `/`, `(`, and `)`.
- Uses MNIST data for digit training and generated samples for arithmetic signs.
- Includes saved model weights in `networkData.json`.

## Setup

Install Python 3.10+ and the dependencies:

```powershell
pip install -r requirements.txt
```

Run the main app:

```powershell
python gui.py
```

Run the single-character test UI:

```powershell
python gui_test.py
```

Run smoke tests:

```powershell
python test.py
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

- `NeuralNetwork.py`: from-scratch feed-forward neural network and backpropagation
- `training.py`: MNIST/sign training and model saving
- `image_processing.py`: centering, scaling, offsets, noise, and image conversion
- `creating_signs.py`: synthetic arithmetic sign generation
- `solving.py`: character segmentation and safe arithmetic expression evaluation
- `gui.py`: full expression drawing UI
- `gui_test.py`: single digit/sign classifier UI

## Notes

The committed `database/` folder contains the MNIST IDX files, and `networkData.json` contains trained weights. For a public portfolio repository, consider adding screenshots or a short demo GIF so visitors can understand the result without running the app.
