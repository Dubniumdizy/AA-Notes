from pathlib import Path
from PyPDF2 import PdfReader
p = Path('main_aa.pdf')
print('exists', p.exists(), 'size', p.stat().st_size)
reader = PdfReader(str(p))
print('pages', len(reader.pages))
for i in range(min(3, len(reader.pages))):
    t = reader.pages[i].extract_text() or ''
    print(f'PAGE {i+1} len={len(t)}')
    print(t[:400])
