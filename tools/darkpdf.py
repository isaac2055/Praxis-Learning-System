#!/usr/bin/env python3
"""Make a PDF dark, without turning it into a picture.

    python3 darkpdf.py paper.pdf                 -> paper.dark.pdf
    python3 darkpdf.py paper.pdf -o out.pdf
    python3 darkpdf.py *.pdf                     -> one .dark.pdf each
    python3 darkpdf.py paper.pdf --tint 2c2c30   -> dark grey instead of black

How it works: each page gets a full-page white rectangle painted in the PDF
blend mode /Difference. Difference against white is exact inversion, so the
page comes out white-on-dark -- margins, headers and the page edge included,
which is the part a viewer's own dark mode never reaches.

The point of doing it this way is what it does NOT do: it never rasterises.
The text objects underneath are untouched, so the output still selects,
copies, searches, and feeds a reference manager or an OCR-free text
extractor exactly as the original did. Rasterising the pages would look the
same and destroy all of that.

Caveat worth knowing: Difference inverts hue as well as lightness, so blue
links read orange and a colour figure reads as a negative. For a paper that
is text and line art this is usually what you want. --skip-images leaves
pages that contain a raster image alone, which is the cheap way to avoid
negative photographs.

Needs: pypdf (already present). No network, nothing installed, originals
never modified.
"""
import argparse
import os
import shutil
import subprocess
import sys

try:
    from pypdf import PdfReader, PdfWriter
    from pypdf.generic import (ArrayObject, BooleanObject, DecodedStreamObject, DictionaryObject,
                               FloatObject, NameObject)
except ImportError:
    sys.exit("needs pypdf:  pip3 install pypdf")


def hex_to_rgb(h):
    h = h.lstrip("#")
    if len(h) != 6:
        sys.exit(f"--tint wants six hex digits, got {h!r}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))


def page_has_image(page):
    try:
        res = page.get("/Resources")
        xo = res.get("/XObject") if res else None
        if not xo:
            return False
        for name in xo:
            if xo[name].get("/Subtype") == "/Image":
                return True
    except Exception:
        pass
    return False


def invert_page(page, rgb, writer):
    """Append a full-page rect drawn in /Difference over the existing content."""
    box = page.mediabox
    x0, y0 = float(box.left), float(box.bottom)
    w, h = float(box.width), float(box.height)

    # An ExtGState that switches the blend mode. Named oddly on purpose so it
    # cannot collide with a name the document already uses.
    gs = DictionaryObject()
    gs[NameObject("/Type")] = NameObject("/ExtGState")
    gs[NameObject("/BM")] = NameObject("/Difference")
    gs[NameObject("/CA")] = FloatObject(1)
    gs[NameObject("/ca")] = FloatObject(1)
    gs_ref = writer._add_object(gs)

    # A blend mode other than Normal is only honoured when the page is a
    # transparency group. Without this most renderers silently fall back to
    # Normal, and the rectangle simply paints the page white.
    if "/Group" not in page:
        grp = DictionaryObject()
        grp[NameObject("/S")] = NameObject("/Transparency")
        grp[NameObject("/CS")] = NameObject("/DeviceRGB")
        grp[NameObject("/I")] = BooleanObject(False)
        grp[NameObject("/K")] = BooleanObject(False)
        page[NameObject("/Group")] = writer._add_object(grp)

    res = page[NameObject("/Resources")]
    if "/ExtGState" not in res:
        res[NameObject("/ExtGState")] = DictionaryObject()
    res[NameObject("/ExtGState")][NameObject("/DarkPdfGS")] = gs_ref

    rect = f"{x0:.3f} {y0:.3f} {w:.3f} {h:.3f} re\nf\n"

    # A page looks white because nothing is painted there, not because white is
    # painted. Differencing against that empty backdrop just yields the source
    # colour and the page comes out WHITER. So lay down a real white backdrop
    # underneath the existing content first; then the overlay has something to
    # inverta. This is the whole trick, and it is why the order matters.
    under = DecodedStreamObject()
    under.set_data((f"q\n1 1 1 rg\n{rect}Q\n").encode("latin-1"))
    under_ref = writer._add_object(under)

    r, g, b = rgb
    over = DecodedStreamObject()
    over.set_data((f"\nq\n/DarkPdfGS gs\n{r:.4f} {g:.4f} {b:.4f} rg\n"
                   f"{rect}Q\n").encode("latin-1"))
    over_ref = writer._add_object(over)

    contents = page.get("/Contents")
    if contents is None:
        page[NameObject("/Contents")] = ArrayObject([under_ref, over_ref])
        return
    # The existing content may be one stream or an array of them. The white
    # backdrop goes first, the inverting rectangle last.
    if isinstance(contents, ArrayObject):
        page[NameObject("/Contents")] = ArrayObject([under_ref, *contents, over_ref])
    else:
        page[NameObject("/Contents")] = ArrayObject(
            [under_ref, page.raw_get("/Contents"), over_ref])


def convert(src, dst, rgb, skip_images):
    reader = PdfReader(src)
    writer = PdfWriter()
    for p in reader.pages:
        writer.add_page(p)

    skipped = 0
    for page in writer.pages:
        if skip_images and page_has_image(page):
            skipped += 1
            continue
        invert_page(page, rgb, writer)

    with open(dst, "wb") as fh:
        writer.write(fh)

    # pypdf expands some documents enormously on write -- one 1.3 MB book came
    # back at 40 MB, while two other papers round-tripped unchanged. It is the
    # objects pypdf cannot keep packed, not anything this script adds, and
    # re-saving through pdfium does not recover it. qpdf does, so use it when
    # it happens to be installed and simply report the damage when it is not.
    if shutil.which("qpdf"):
        tmp = dst + ".qpdf.tmp"
        try:
            subprocess.run(["qpdf", "--object-streams=generate",
                            "--compress-streams=y", dst, tmp],
                           check=True, capture_output=True)
            os.replace(tmp, dst)
        except Exception:
            if os.path.exists(tmp):
                os.unlink(tmp)
    return len(writer.pages), skipped


def main():
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("pdfs", nargs="+")
    ap.add_argument("-o", "--out", help="output path (only with a single input)")
    ap.add_argument("--tint", default="ffffff",
                    help="colour differenced against the page; ffffff (default) is a "
                         "true invert, slightly lower gives a softer black")
    ap.add_argument("--skip-images", action="store_true",
                    help="leave pages containing a raster image untouched, so "
                         "photographs do not come out as negatives")
    a = ap.parse_args()

    if a.out and len(a.pdfs) > 1:
        sys.exit("-o takes a single input")
    rgb = hex_to_rgb(a.tint)

    for src in a.pdfs:
        if not os.path.isfile(src):
            print(f"  skip (not a file): {src}")
            continue
        dst = a.out or os.path.splitext(src)[0] + ".dark.pdf"
        if os.path.abspath(dst) == os.path.abspath(src):
            sys.exit(f"refusing to overwrite the original: {src}")
        n, skipped = convert(src, dst, rgb, a.skip_images)
        note = f", {skipped} left light (images)" if skipped else ""
        before, after = os.path.getsize(src), os.path.getsize(dst)
        size = f", {after / 1e6:.1f} MB"
        if after > 2 * before and after > 5e6:
            size += (f" -- up from {before / 1e6:.1f} MB. pypdf could not keep this "
                     f"one packed; `brew install qpdf` and re-run to get the size back")
        print(f"  {os.path.basename(dst)}  ({n} pages{note}{size})")


if __name__ == "__main__":
    main()
