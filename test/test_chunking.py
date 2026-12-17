from rag.pdf_loader import extract_text_from_pdf
from rag.text_splitter import split_text

pdf_path = "data/documents/GlobalEVOutlook2026.pdf"

# Step 1: Extract PDF text
text = extract_text_from_pdf(pdf_path)

# Step 2: Split extracted text into chunks
chunks = split_text(text)

# Step 3: Display results
print("Total extracted characters:", len(text))
print("Total chunks generated:", len(chunks))

print("\nFirst chunk:")
print(chunks[0])

print("\nSecond chunk:")
print(chunks[1])

print("\nLast chunk length:", len(chunks[-1]))