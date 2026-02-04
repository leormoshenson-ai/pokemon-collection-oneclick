import os
import pandas as pd
import easyocr
import cv2

# -----------------------------
# Setup paths
# -----------------------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCAN_DIR = os.path.join(BASE_DIR, "scans")
OUT_DIR = os.path.join(BASE_DIR, "output")
os.makedirs(OUT_DIR, exist_ok=True)

# -----------------------------
# Detect GPU automatically
# -----------------------------
try:
    import torch
    GPU_AVAILABLE = torch.cuda.is_available() or getattr(torch.backends, "mps", None) is not None
except:
    GPU_AVAILABLE = False

print(f"Initializing OCR (GPU available: {GPU_AVAILABLE})...")

# -----------------------------
# Initialize EasyOCR readers
# -----------------------------
# Each non-English language must be paired with English
reader_en      = easyocr.Reader(['en'], gpu=GPU_AVAILABLE)
reader_ja      = easyocr.Reader(['ja','en'], gpu=GPU_AVAILABLE)
reader_ko      = easyocr.Reader(['ko','en'], gpu=GPU_AVAILABLE)
reader_ch_sim  = easyocr.Reader(['ch_sim','en'], gpu=GPU_AVAILABLE)
reader_ch_tra  = easyocr.Reader(['ch_tra','en'], gpu=GPU_AVAILABLE)

# -----------------------------
# Scan images
# -----------------------------
rows = []

for file in os.listdir(SCAN_DIR):
    if not file.lower().endswith((".png", ".jpg", ".jpeg")):
        print(f"Skipping non-image file: {file}")
        continue

    path = os.path.join(SCAN_DIR, file)
    print(f"\nScanning: {file}")

    # Load image safely
    img = cv2.imread(path)
    if img is None:
        print(f"Failed to read image: {file}, skipping...")
        continue

    # Run OCR for all languages
    results = []
    try:
        results += reader_en.readtext(img, detail=0)
        results += reader_ja.readtext(img, detail=0)
        results += reader_ko.readtext(img, detail=0)
        results += reader_ch_sim.readtext(img, detail=0)
        results += reader_ch_tra.readtext(img, detail=0)
    except Exception as e:
        print(f"OCR failed for {file}: {e}")
        continue

    text = " ".join(results)
    rows.append({"filename": file, "raw_text": text})

# -----------------------------
# Save catalog
# -----------------------------
df = pd.DataFrame(rows)
out_path = os.path.join(OUT_DIR, "collection.csv")
df.to_csv(out_path, index=False, encoding="utf-8-sig")

print("\nDONE")
print(f"Catalog saved to: {out_path}")
