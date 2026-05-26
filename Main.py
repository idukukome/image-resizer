import cv2

# --- Ask for your image name ---
name = input("Enter image name (e.g. photo.jpg): ")

img = cv2.imread(name)
if img is None:
    print("Image not found. Make sure it's in the same folder.")
    exit()

# --- Define sizes you want ---
sizes = {
    "small": (320, 320),
    "medium": (640, 640),
    "large": (1080, 1080)
}

# --- Resize and save ---
for label, (w, h) in sizes.items():
    resized = cv2.resize(img, (w, h))
    out_name = f"{label}_{name}"
    cv2.imwrite(out_name, resized)
    print(f"Saved: {out_name}")

print("Done resizing your image.")
