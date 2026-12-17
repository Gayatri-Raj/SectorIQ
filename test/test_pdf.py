from rag.pdf_loader import extract_text_from_pdf

pdf_path = "data/documents/GlobalEVOutlook2026.pdf"

text = extract_text_from_pdf(pdf_path)

print("Total extracted characters:", len(text))
print("Extracted page markers:", text.count("--- Page"))
print("First 500 characters:")
print(text[:500])
print("\nLast 500 characters:")
print(text[-500:])