# Handwritten Problem Solver

A Tkinter app that recognizes handwritten digits and arithmetic signs, then evaluates the expression. The neural network, training loop, image augmentation, and simple expression segmentation are implemented from scratch in Python.

## Features

- Draw digits with the left mouse button.
- Draw operators with the right mouse button.
- Supports `+`, `-`, `*`, `/`, `(`, and `)`.
- Uses MNIST data for digit training and generated samples for arithmetic signs.
- Includes saved model weights in `models/networkData.json`.

## Screenshots

Arithmetic expression recognition:

![Arithmetic recognition example 1](screenshots/operation-1.png)
![Arithmetic recognition example 2](screenshots/operation-2.png)

Digit recognition:

![Digit recognition example 1](screenshots/digit-1.png)
![Digit recognition example 2](screenshots/digit-2.png)

Sign recognition:

![Sign recognition example 1](screenshots/sign-1.png)
![Sign recognition example 2](screenshots/sign-2.png)

## Install

Install Python 3.10 or newer, then clone the repository and enter the project folder:

```powershell
git clone <repository-url>
cd NumberRecognition
```

Create and activate a virtual environment.

On Windows:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the dependencies:

```powershell
pip install -r requirements.txt
```

## Run

The trained model is already included in `models/networkData.json`, so you can run the apps immediately after installing dependencies.

Run the arithmetic expression recognizer:

```powershell
python src/gui.py
```

Run the single digit/sign recognizer:

```powershell
python src/gui_test.py
```

Evaluate the saved model from the command line:

```powershell
python scripts/evaluate.py --mode digits
python scripts/evaluate.py --mode signs
```

Retrain the model:

```powershell
python scripts/training.py --mode digits
python scripts/training.py --mode signs
```

Test training without changing the included model:

```powershell
python scripts/training.py --mode signs --sample-limit 120 --batch-size 20 --new-sample-size 0 --skip-test --output models/training-test.json
```

This writes a temporary model to `models/training-test.json` and leaves `models/networkData.json` unchanged.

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
