from pathlib import Path
from pypdf import PdfWriter

def merge_pdfs(pdfs: list[Path], output: Path):
    errors = []

    with PdfWriter() as writer:
        for pdf in pdfs:
            try:
                writer.append(pdf)
            except Exception as e:
                errors.append(f"{pdf}: {e}")

        if len(errors) == len(pdfs):
            return None, errors

        output.parent.mkdir(parents=True, exist_ok=True)

        with open(output, "wb") as f:
            writer.write(f)

    return output, errors