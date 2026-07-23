from pathlib import Path
from tkinter import Tk, messagebox

from dialogs import select_pdfs, select_output_file
from merger import merge_pdfs

def main():
    root = Tk()
    root.withdraw()

    try:
        pdfs = select_pdfs()
        if not pdfs:
            return
        if len(pdfs) < 2:
            messagebox.showwarning("Aviso", "Seleccione al menos dos archivos PDF para fusionar.")
            return
        output = select_output_file()
        if not output:
            return

        result, errors = merge_pdfs(pdfs, output)

        if result is None:
            messagebox.showerror("Error", "No se pudo crear el PDF.")
            return
        if errors:
            messagebox.showwarning("Completado con advertencias", "\n".join(errors))
        else:
            messagebox.showinfo("Completado", "PDF creado correctamente.")

    except Exception as e:
        messagebox.showerror("Error", f"Ocurrió un error:\n{e}")

    finally:
        root.destroy()

if __name__ == "__main__":
    main()