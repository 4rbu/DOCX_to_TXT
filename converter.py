from docx import Document
import os
import re

# Folder where Chrome saves your DOCX files
downloads = os.path.join(os.path.expanduser("~"), "Downloads")

for docx_name in os.listdir(downloads):
    if not docx_name.lower().endswith(".docx"):
        continue

    docx_path = os.path.join(downloads, docx_name)

    # --- get number from start of filename, before first dot ---
    # example: "55. My Pregnant Sister-..." -> "55"
    base_name = os.path.splitext(docx_name)[0]
    number = base_name.split('.')[0].strip()

    # safety: skip if first part is not a number
    if not number.isdigit():
        print("Skip (no leading number):", docx_name)
        continue

    # open docx
    doc = Document(docx_path)
    paragraphs = [p.text for p in doc.paragraphs]
    if not paragraphs:
        print("Empty file, skipped:", docx_name)
        continue

    title = paragraphs[0].strip()
    if not title.endswith('.'):
        title += '.'

    body = ' '.join(p.strip() for p in paragraphs[1:])
    body = re.sub(r'\s+', ' ', body).strip()

    text_out = title + "\n\n" + body

    txt_name = f"{number}.txt"          # 55 -> 55.txt, 56 -> 56.txt, etc.
    txt_path = os.path.join(downloads, txt_name)

    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text_out)

    print("Saved:", txt_path)