from docx2pdf import convert
import os
import sys

files = [
    "CERTIFIED_Handover_Details_Bridgestone.docx",
    "CERTIFIED_Estrategia_Gestion_DevOps.docx",
    "CERTIFIED_Training_Reporte_Horas.docx"
]

for f in files:
    if os.path.exists(f):
        try:
            print(f"Converting {f} to PDF...")
            # On windows this requires Word installed
            convert(f)
        except Exception as e:
            print(f"Error converting {f}: {e}")
    else:
        print(f"File {f} not found.")
