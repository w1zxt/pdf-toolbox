from app import write_pages
from pypdf import PdfWriter,PdfReader
def test_extract(tmp_path):
    a=tmp_path/"a.pdf";b=tmp_path/"b.pdf"
    w=PdfWriter();w.add_blank_page(100,100);w.add_blank_page(200,100)
    with a.open("wb") as f:w.write(f)
    write_pages([a],b,[1])
    assert len(PdfReader(b).pages)==1
    assert float(PdfReader(b).pages[0].mediabox.width)==200
