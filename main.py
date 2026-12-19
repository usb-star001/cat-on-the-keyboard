import os
import shutil
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "artwork.jpg")
    if not os.path.isfile(src):
        raise SystemExit(f"missing artwork: {src}")
    with open(src, "rb") as fh:
        magic = fh.read(3)
    if magic != b"\xff\xd8\xff":
        raise SystemExit("artwork.jpg is not a JPEG")
    size = os.path.getsize(src)
    if size > 1048576:
        raise SystemExit(f"artwork too large: {size} bytes")
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"wrote {dst} ({os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
