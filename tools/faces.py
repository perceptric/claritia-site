"""Small square faces for avatars, cut from photos we already use (docs/photos.json, assets/recook/photos). They stand in
for whoever sends a sample email or post, and are never shown as customers.
Each is the photo, then where the square starts (x, y) and its size, in the photo's own pixels.
After changing one: python3 tools/faces.py"""
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
FACES = {
    "founders": ("recook/photos/founders.webp", 178, 190, 340), "man-denim": ("photos/man-denim-shirt.webp", 130, 110, 400),
    "woman-ponytail": ("photos/woman-laptop-smile.webp", 290, 55, 290), "woman-blue": ("email-photos/general-book-a-call-welcome.jpg", 455, 95, 230), "man-apron": ("recook/photos/shop.webp", 395, 45, 240),
    "woman-scarf": ("photos/woman-scarf-phone.webp", 133, 25, 250), "man-suit": ("photos/man-in-suit.webp", 240, 40, 260),
    "woman-hoops": ("recook/photos/heroL.webp", 10, 0, 520), "man-red": ("photos/man-explaining.webp", 302, 20, 160),
    "woman-studio": ("email-photos/agency-project-inquiry-welcome.jpg", 493, 10, 200), "man-laugh": ("photos/man-big-laugh.webp", 65, 70, 540),
    "woman-long-hair": ("photos/woman-glasses-laptop.webp", 177, 165, 290), "man-white-shirt": ("photos/team-lunch.webp", 415, 50, 200),
    "woman-braids": ("recook/photos/endL.webp", 81, 130, 380), "man-gray": ("photos/man-smiling-office.webp", 190, 75, 290),
    "woman-board": ("recook/photos/consult.webp", 477, 50, 190), "woman-curls": ("recook/photos/heroR.webp", 72, 20, 260),
    "man-beard": ("email-photos/saas-product-webinar-welcome.jpg", 262, 130, 170), "woman-notes": ("photos/interview-notes.webp", 469, 65, 200),
    "woman-laughing": ("photos/woman-laughing-laptop.webp", 198, 175, 300),
}


def face(name: str) -> str:
    assert name in FACES, name
    return f"/assets/photos/faces/{name}.webp"


if __name__ == "__main__":
    out = ROOT / "assets/photos/faces"
    out.mkdir(exist_ok=True)
    for name, (src, x, y, n) in FACES.items():
        subprocess.run(["convert", str(ROOT / "assets" / src), "-crop", f"{n}x{n}+{x}+{y}", "+repage", "-resize", "144x144", "-quality", "82", str(out / f"{name}.webp")], check=True)
    print(f"wrote {len(FACES)} faces")
