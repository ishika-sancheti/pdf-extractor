import pandas as pd
import pdfquery

pdf=pdfquery.PDFQuery(r"C:\Users\Ishika\pdf-extractor\data\Master.pdf")
pdf.load(1,68)

groups={}
current=None

for e in pdf.tree.getroot().iter():
    if e.tag.startswith("LTText") and (e.text or "").strip():
        x=float(e.get("x0"))
        text=e.text.strip()
        if x==60:
            current=text
            groups[current]=[]
        elif x==70 and current:
            groups[current].append(text)
        # print(e.get("x0"), e.get("y0"), e.text.strip())

for name, members in groups.items():
    print("Group:  " if members else "Company:  ", name)
    for member in members:
        print(" ", member)

