# Slime Pet 2

2D Game created using Python and Raylib library.

## Requirements

- Linux, macOS or Windows
- [pyenv](https://github.com/pyenv/pyenv) with the [pyenv-virtualenv](https://github.com/pyenv/pyenv-virtualenv) plugin
- Python 3.13.4

## Setup

### Python installation with pyenv

```bash
pyenv install 3.13.4
```

### Creating virtual environment

```bash
pyenv virtualenv 3.13.4 .venv
pyenv local .venv
```

Environment activates automatically whenever you enter the project directory. To activate it manually instead:

```bash
pyenv activate slime-pet-2
```

### Package installation 

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

## Running

From the project root:

```bash
python main.py
```
