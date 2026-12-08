import argparse
from pathlib import Path
from pypdf import PdfReader,PdfWriter

def write_pages(inputs,output,pages=None):
    output=Path(output)
    if output.exists(): raise FileExistsError(output)
    writer=PdfWriter()
    for path in inputs:
        reader=PdfReader(path)
        if reader.is_encrypted: raise ValueError("Encrypted PDFs are not supported")
        selected=range(len(reader.pages)) if pages is None else pages
        for index in selected:
            if not 0<=index<len(reader.pages): raise ValueError("Page out of range")
            writer.add_page(reader.pages[index])
    with output.open("xb") as f: writer.write(f)
def main():
    p=argparse.ArgumentParser();s=p.add_subparsers(dest="command",required=True)
    m=s.add_parser("merge");m.add_argument("output");m.add_argument("inputs",nargs="+")
    e=s.add_parser("extract");e.add_argument("input");e.add_argument("output");e.add_argument("pages",nargs="+",type=int)
    a=p.parse_args()
    if a.command=="merge": write_pages(a.inputs,a.output)
    else: write_pages([a.input],a.output,[i-1 for i in a.pages])
if __name__=="__main__": main()
