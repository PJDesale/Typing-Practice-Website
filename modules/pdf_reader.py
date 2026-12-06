import pdfplumber
def extract_pdf(uploaded):
    pages=[]
    with pdfplumber.open(uploaded) as pdf:
        for p in pdf.pages:
            t=p.extract_text()
            if t: pages.append(t)
    return "\n\n".join(pages).strip()
