# Simple Calculator

A lightweight calculator web application built with Flask, HTML, and CSS. The application provides a browser-based interface for entering arithmetic expressions and displays the calculated result.

## Features

- Addition, subtraction, multiplication, and division
- Numeric keypad with a clear button
- Server-side calculation using Flask
- Simple, centered calculator interface
- Error display for invalid expressions
- Support for Python `math` functions in the current backend implementation

## Project structure

```text
New folder/
├── app.py
└── templates/
    └── calculator.html
```

### Files

- `app.py` creates the Flask application, renders the calculator page, and handles calculation requests.
- `templates/calculator.html` contains the calculator interface, styling, buttons, and form.

## Requirements

- Python 3.8 or newer
- Flask

## Installation

Clone the repository and move into the application directory:

```bash
git clone https://github.com/Varun-2024004778/simple-calculator.git
cd simple-calculator/"New folder"
```

Create and activate a virtual environment:

### Windows PowerShell

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install Flask:

```bash
python -m pip install Flask
```

## Running the application

From the `New folder` directory, start the Flask server:

```bash
python app.py
```

Then open the following URL in a browser:

```text
http://127.0.0.1:5000/
```

## How it works

1. A `GET` request to `/` renders the calculator page.
2. The calculator form submits the expression to `/calculate` with a `POST` request.
3. Flask reads the submitted `expression` value.
4. The backend evaluates the expression and renders the result in the calculator display.
5. Invalid expressions are displayed as `Error`.

Examples:

```text
7+5
12/4
3*8-2
```

## Endpoint

### `POST /calculate`

The endpoint accepts the following form field:

| Field | Type | Description |
|---|---|---|
| `expression` | string | Arithmetic expression submitted by the calculator |

The response is the calculator page with the result shown in the display.

## Important safety note

The current implementation uses Python's `eval()` to evaluate submitted expressions. Although restricted globals are provided, this approach should not be exposed to untrusted users in a production environment. A safe arithmetic parser or an allowlist-based evaluator should be used before deploying publicly.

The application also runs with Flask debug mode enabled by default. Disable debug mode and use a production WSGI server for deployment.

## Possible improvements

- Replace `eval()` with a safe arithmetic expression parser.
- Add decimal-point and parentheses buttons.
- Add keyboard input support.
- Add automated tests for valid expressions, invalid input, and division by zero.
- Add a `requirements.txt` file for reproducible installation.
- Improve accessibility with labels, focus styles, and keyboard navigation.
- Add a license file to clarify redistribution terms.

## License

No license is currently specified for this repository.
