import PyPDF2
def extract_pdf_text(pdf):
    reader=PyPDF2.PdfReader(pdf)
    text=""
    for p in reader.pages:
        t=p.extract_text()
        if t:text+=t+"\n"
    return text
