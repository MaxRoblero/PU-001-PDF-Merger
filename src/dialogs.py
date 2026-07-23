from pathlib import Path
from tkinter import filedialog

def select_pdfs():
    files = filedialog.askopenfilenames(
        title="Selecciona los archivos PDF",
        filetypes=[
            ("Archivos PDF", "*.pdf")
        ]
    )

    return [Path(file) for file in files]

def select_output_file():
    file = filedialog.asksaveasfilename(
        title="Guardar PDF",
        defaultextension=".pdf",
        filetypes=[("Archivos PDF", "*.pdf")]
    )
    return Path(file) if file else None
