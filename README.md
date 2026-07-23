# PU-001 PDF Merger

A simple desktop utility for merging multiple PDF files into a single document.

## Features

- Select multiple PDF files
- Merge PDFs into one file
- Choose the output location and filename
- Handles invalid or corrupted PDF files without stopping the entire process
- Creates the output directory automatically if it does not exist
- Simple graphical interface using Tkinter

## Requirements

- Python 3.10+
- pypdf

## Installation

Clone the repository:

```bash
git clone <repository-url>
```

Navigate to the project folder:

```bash
cd PU-001-PDF-Merger
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Usage

Run the application:

```bash
python src/main.py
```

1. Select the PDF files you want to merge.
2. Choose the output location and filename.
3. The application will create the merged PDF.

## Project Structure

```bash
PU-001-PDF-Merger/
│
├── src/
│   ├── main.py       # Application entry point
│   ├── merger.py     # PDF merging logic
│   └── dialogs.py    # File selection dialogs
│
├── requirements.txt
└── README.md
```

## Notes

- The application interface and dialog messages are currently written in Spanish.
- PDF processing is handled using the pypdf library.
- The project is part of the Python Utilities series.

## License

This project is licensed under the MIT License.

---