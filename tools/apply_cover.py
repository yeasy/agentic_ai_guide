"""Reuse the introduction's full-resolution JPEG on the mdPress title page."""

from pathlib import Path
import sys

from pikepdf import Dictionary, Name, Pdf

COVER = Path(__file__).resolve().parents[1] / "_images/cover.jpg"
URL = "https://baohua.ai/"


def find_artwork(pdf, artwork):
    for page in pdf.pages:
        for _, obj in page.Resources.get("/XObject", {}).items():
            if obj.get("/Subtype") == Name.Image and obj.read_raw_bytes() == artwork:
                return obj
    raise ValueError(f"Include {COVER.name} at full resolution in the introduction")


def apply_cover(path):
    artwork = COVER.read_bytes()
    with Pdf.open(path, allow_overwriting_input=True) as pdf:
        image = find_artwork(pdf, artwork)
        page = pdf.pages[0]
        # Keep the page object and dimensions so links and page numbers stay intact.
        _, _, width, height = map(float, page.MediaBox)
        scaled = height * int(image.Width) / int(image.Height)
        left = (width - scaled) / 2
        page.Resources = Dictionary(XObject=Dictionary(Cover=image))
        page.Contents = pdf.make_stream(
            f"q {scaled:.4f} 0 0 {height:.4f} {left:.4f} 0 cm /Cover Do Q".encode("ascii")
        )
        # Center the link on the imprint, 6.45% above the bottom of the artwork.
        rect = [width * .33, height * .03, width * .67, height * .10]
        page.Annots = [pdf.make_indirect(Dictionary(
            Type=Name.Annot, Subtype=Name.Link, Rect=rect, Border=[0, 0, 0],
            Contents=URL, A=Dictionary(S=Name.URI, URI=URL),
        ))]
        pdf.save(path)

    with Pdf.open(path) as result:
        first = result.pages[0]
        if first.Resources.XObject.Cover.read_raw_bytes() != artwork or str(first.Annots[0].A.URI) != URL:
            raise ValueError("PDF cover or website link did not survive export")


if __name__ == "__main__":
    apply_cover(Path(sys.argv[1]))
