from docx2pdf import convert
import os

f = "CERTIFIED_Handover_Details_Beiersdorf.docx"
if os.path.exists(f):
    try:
        print(f"Converting {f} to PDF...")
        convert(f)
    except Exception as e:
        print(f"Error converting {f}: {e}")
else:
    print(f"File {f} not found.")
