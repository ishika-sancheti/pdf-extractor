import pdfplumber, camelot
import pandas as pd

with pdfplumber.open(“report.pdf”) as pdf:
for page in pdf.pages:
    tables=camelot.read_pdf("financial_report.pdf", pages='1')
    # text = page.extract_text()
df=tables[0].df
df.to_excel("output.xlsx", index=False)
print(text)