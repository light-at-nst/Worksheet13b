# ASCII QR Generator

A simple Python CLI utility that converts text into ASCII art using `pyfiglet` and generates a QR code containing the resulting ASCII text using `qrcode`.

## Libraries Used

- **pyfiglet** – Converts ordinary text into decorative ASCII-art banners.
- **qrcode** – Generates QR codes from the ASCII-art text produced by `pyfiglet`.

## Requirements

- Python 3
- pyfiglet
- qrcode
- Pillow (for image generation)

## Installation

```bash
pip install pyfiglet "qrcode[pil]"
```

or

```bash
pip install -r requirements.txt
```

## Usage

Run the program interactively:

```bash
python3 asciiqr.py
```

The program prompts for the text and output filename.

Alternatively, provide both as command-line arguments:

```bash
python3 asciiqr.py "Hello World" output.png
```

The output filename is optional. If omitted, the program prompts for it. Leaving the filename empty saves the QR code as `qrcode.png`.

## How It Works

1. Accepts text through command-line arguments or interactive input.
2. Converts the text into ASCII art using `pyfiglet`.
3. Passes the generated ASCII text to `qrcode`.
4. Saves the resulting QR code as an image.

## Limitations

- Uses the default FIGlet font.
- Does not currently support custom QR code configuration.
- Large ASCII-art outputs can produce dense QR codes that may be difficult to scan.
- Does not provide a graphical interface or automatic output directory management.

## Project Files

| File | Purpose |
|---|---|
| `figlet.py` | Basic pyfiglet exploration |
| `qrc.py` | Basic qrcode exploration |
| `asciiqr.py` | Combined ASCII QR Generator |

