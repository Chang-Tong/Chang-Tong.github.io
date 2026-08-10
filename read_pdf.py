import pypdf

reader = pypdf.PdfReader(open('/Users/dongair/Documents/kimi/workspace/resume.pdf', 'rb'))
for i, page in enumerate(reader.pages):
    text = page.extract_text()
    print(f"=== Page {i+1} ===")
    print(text)
    print()
