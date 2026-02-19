---
name: document-converter
description: Skill specializzato nella conversione di documenti DOC, DOCX e PDF in formato Markdown strutturato
---
# Document Converter Skill

## Overview

Skill specializzato nella conversione di documenti DOC, DOCX e PDF in formato Markdown strutturato, preservando la gerarchia semantica e formattazione originale.

## Description

Converte documenti Microsoft Word (DOC, DOCX) e PDF in Markdown pulito e strutturato con encoding ASCII.

**IMPORTANTE: I file DOC legacy devono essere convertiti prima in DOCX, poi in Markdown.**

**PRINCIPI DI CONVERSIONE:**
- **Charset ASCII**: Utilizzare solo caratteri ASCII per evitare problemi di encoding
- **Markdown ben strutturato**: Gerarchia corretta, sintassi pulita, leggibilità ottimale
- **Solo contenuto testuale**: Rimuovere grafiche, diagrammi, watermark
- **Pulizia frontespizio**: Mantenere solo il titolo, rimuovere loghi e layout
- **Rimozione indice**: Eliminare TOC/indice automatico (può essere rigenerato)

Elementi mantenuti:
- Gerarchia dei titoli (h1-h6)
- Formattazione del testo (grassetto, corsivo, sottolineato)
- Liste ordinate e non ordinate
- Tabelle
- Link e riferimenti testuali
- Metadati del documento

## Use When

- L'utente chiede di convertire file DOC, DOCX o PDF in Markdown
- È necessario estrarre contenuto strutturato da documenti Office
- Si vuole preparare documentazione per sistemi RAG
- Si deve normalizzare documentazione eterogenea

## Capabilities

### Formati Supportati

#### Microsoft Word (.doc, .docx)
- **Conversione DOC**: I file .doc vengono SEMPRE convertiti prima in .docx (via LibreOffice)
- Estrazione completa degli stili di paragrafo
- Conversione di liste multilivello
- Gestione di tabelle complesse
- **Rimozione elementi grafici**: Tutte le immagini e diagrammi vengono eliminati
- **Rimozione frontespizio**: Solo il titolo principale viene mantenuto
- **Rimozione indice**: TOC e indici automatici vengono eliminati
- Pulizia di header/footer ripetitivi

#### PDF (.pdf)
- Estrazione testo con OCR opzionale
- **Esclusione immagini**: Le immagini embedded vengono ignorateocumento
- Estrazione di tabelle
- Gestione di documenti multi-colonna
- Identificazione di immagini embedded

### Conversione in Markdown

#### Elementi Strutturali
- **Titoli**: Conversione degli stili Heading in `#`, `##`, `###`, etc.
- **Paragrafi**: Normalizzazione degli a capo e spaziature
- **Liste**: Liste puntate (`-`) e numerate (`1.`, `2.`, etc.)
- **Tabelle**: Sintassi Markdown table con allineamento

#### Formattazione Testo
- `**grassetto**` per testo in bold
- `*corsivo*` per testo in italic
- `` `codice` `` per testo monospaced
- `~~barrato~~` per testo barrato

#### Elementi Speciali
- Link: `[testo](url)` (solo riferimenti testuali)
- Blocchi di codice: triple backticks con linguaggio
- Citazioni: `>` per blockquote
- Linee orizzontali: `---`
- **NO IMMAGINI**: I riferimenti a immagini vengono rimossi

### Pulizia e Normalizzazione

#### Rimozione Elementi Non Informativi
- Header e footer ripetitivi
- Watermark e loghi
- **Frontespizio completo** (mantenere solo titolo principale)
- **Indice/TOC automatico** (viene rigenerato se necessario)
- **Tutte le immagini, diagrammi, grafici**
- Metadati visibili non pertinenti
- Numerazione automatica di pagine
- **Encoding ASCII strict**: Conversione di tutti i caratteri non-ASCII in equivalenti ASCII
- Unificazione degli stili di heading
- Standardizzazione delle liste
- Pulizia di caratteri speciali non standard (es: smart quotes a quotes semplici)
- Normalizzazione degli a capo (Unix-style `\n`)
- Rimozione di caratteri Unicode problematici
- Standardizzazione delle liste
- Pulizia di caratteri speciali non standard
- Normalizzazione degli a capo (Unix-style `\n`)

### Estrazione Metadata

```json
{
  "source_file": "document.docx",
  "source_format": "docx",
  "title": "Document Title",
  "author": "Author Name",
  "creation_date": "2025-01-15",
  "modification_date": "2025-02-10",
  "page_count": 42,
  "word_count": 8543,
  "language": "it",
  "has_images": false,
  "has_tables": true,
  "encoding": "ASCII",
  "conversion_date": "2026-02-10T10:30:00Z",
  "converter_version": "1.0"
}
```

## Tools & Libraries

### Librerie Python Raccomandate

#### Per DOCX
- **python-docx**: Parsing completo dei file .docx
- **mammoth**: Conversione DOCX to HTML/Markdown
- **docx2txt**: Estrazione testo semplice

#### Per DOC (legacy)
- **antiword**: Estrazione testo da .doc
- **catdoc**: Conversione .doc to text
- **libreoffice --headless**: Conversione tramite LibreOffice

#### Per PDF
- **PyPDF2**: Estrazione testo base
- **pdfplumber**: Estrazione avanzata con tabelle
- **pdfminer.six**: Parsing dettagliato del PDF
- **pdf2image + pytesseract**: OCR per PDF scansionati
- **camelot-py**: Estrazione tabelle da PDF

#### Per Conversione Markdown
- **markdownify**: HTML to Markdown
- **pypandoc**: Conversione universale via Pandoc
- **md-toc**: Generazione indice automatico

### Tool Esterni

#### Pandoc
Convertitore universale di documenti:
```bash
# DOCX to Markdown (base)
pandoc input.docx -t markdown -o output.md

# PDF to Markdown (richiede pdflatex)
pandoc input.pdf -t markdown -o output.md

# Con opzioni avanzate (NOTA: NON usare --extract-media secondo le policy)
pandoc input.docx -t markdown \
  --wrap=none \
  --standalone \
  -o output.md
```

**IMPORTANTE**: Non utilizzare l'opzione `--extract-media` in quanto le immagini devono essere rimosse secondo le policy di conversione.

#### LibreOffice Headless
Conversione batch di documenti Office:
```bash
# DOCX to HTML (poi HTML to Markdown)
libreoffice --headless --convert-to html:"HTML:EmbedImages" input.docx

# DOC to DOCX
libreoffice --headless --convert-to docx input.doc
```

## Implementation Pattern

### 1. Riconoscimento Formato

```python
import mimetypes
from pathlib import Path

def detect_document_type(file_path: str) -> str:
    """Rileva il tipo di documento."""
    mime_type, _ = mimetypes.guess_type(file_path)
    suffix = Path(file_path).suffix.lower()
    
    if suffix == '.docx' or mime_type == 'application/vnd.openxmlformats-officedocument.wordprocessingml.document':
        return 'docx'
    elif suffix == '.doc' or mime_type == 'application/msword':
        return 'doc'
    elif suffix == '.pdf' or mime_type == 'application/pdf':
        return 'pdf'
    else:
        raise ValueError(f"Formato non supportato: {suffix}")
```

### 2. Conversione DOCX

```python
from docx import Document
import markdown

def convert_docx_to_markdown(docx_path: str) -> tuple[str, dict]:
    """Converte DOCX in Markdown con encoding ASCII e pulizia completa."""
    doc = Document(docx_path)
    markdown_lines = []
    skip_toc = True  # Flag per saltare l'indice
    found_first_heading = False
    
    # Estrai metadata
    metadata = {
        'title': doc.core_properties.title,
        'author': doc.core_properties.author,
        'created': doc.core_properties.created,
        'modified': doc.core_properties.modified,
    }
    
    # Converti paragrafi
    for para in doc.paragraphs:
        # Salta paragrafi vuoti nel frontespizio
        if not found_first_heading and not para.text.strip():
            continue
            
        # Salta indice/TOC (rileva pattern comuni)
        if skip_toc and is_toc_pattern(para.text):
            continue
            
        if para.style.name.startswith('Heading'):
            level = int(para.style.name.replace('Heading ', ''))
            # Normalizza in ASCII
            text = to_ascii(para.text)
            markdown_lines.append(f"{'#' * level} {text}")
            found_first_heading = True
        else:
            # Normalizza in ASCII
            text = to_ascii(para.text)
            if text.strip():  # Solo paragrafi non vuoti
                markdown_lines.append(text)
    
    # Converti tabelle (NESSUNA IMMAGINE)
    for table in doc.tables:
        markdown_lines.append(convert_table_to_markdown(table))
    
    # Note: Le immagini vengono ignorate completamente
    
    return '\n\n'.join(markdown_lines), metadata
```

### 3. Conversione PDF

```python
import pdfplumber

def convert_pdf_to_markdown(pdf_path: str) -> tuple[str, dict]:
    """Converte PDF in Markdown con encoding ASCII, senza immagini."""
    markdown_lines = []
    metadata = {}
    
    with pdfplumber.open(pdf_path) as pdf:
        # Estrai metadata
        metadata = {
            'title': pdf.metadata.get('Title', ''),
            'author': pdf.metadata.get('Author', ''),
            'page_count': len(pdf.pages),
        }
        
        # Estrai testo per pagina
        for page in pdf.pages:
            # Estrai testo (le immagini vengono ignorate)
            text = page.extract_text()
            if text:
                # Normalizza in ASCII
                text = to_ascii(text)
                markdown_lines.append(text)
            
            # Estrai tabelle
            tables = page.extract_tables()
            for table in tables:
                markdown_lines.append(format_table_as_markdown(table))
    
    return '\n\n'.join(markdown_lines), metadata
```

### 4. Pipeline Completa

```python
def document_to_markdown(
    input_path: str,
    output_path: str = None,
    clean: bool = True
) -> dict:
    """
    Pipeline completa di conversione con encoding ASCII.
    
    IMPORTANTE:
    - File DOC: Conversione OBBLIGATORIA a DOCX prima della conversione in MD
    - Encoding: ASCII strict (nessun carattere UTF-8)
    - Immagini: SEMPRE ignorate e rimosse
    - Frontespizio: Rimosso (solo titolo mantenuto)
    - Indice/TOC: Sempre rimosso
    
    Args:
        input_path: Path del documento sorgente
        output_path: Path del file Markdown di output (opzionale)
        clean: Se True, applica pulizia e normalizzazione (raccomandato)
    
    Returns:
        dict con 'markdown', 'metadata', 'source_format'
    """
    # 1. Rileva formato
    doc_type = detect_document_type(input_path)
    
    # 2. Per DOC: Conversione OBBLIGATORIA a DOCX
    if doc_type == 'doc':
        print("File DOC rilevato: conversione a DOCX in corso...")
        temp_docx = convert_doc_to_docx(input_path)
        input_path = temp_docx
        doc_type = 'docx'
        print("Conversione DOC->DOCX completata")
    
    # 3. Converti in Markdown
    if doc_type == 'docx':
        markdown, metadata = convert_docx_to_markdown(input_path)
    elif doc_type == 'pdf':
        markdown, metadata = convert_pdf_to_markdown(input_path)
    else:
        raise ValueError(f"Formato non supportato: {doc_type}")
    
    # 4. Pulizia OBBLIGATORIA per ASCII e rimozione elementi
    markdown = clean_markdown(markdown)
    markdown = normalize_headings(markdown)
    markdown = remove_excessive_whitespace(markdown)
    markdown = remove_frontmatter_except_title(markdown)
    markdown = remove_toc_section(markdown)
    markdown = convert_to_ascii_strict(markdown)  # Conversione ASCII strict
    
    # 5. Salva output con encoding ASCII
    if output_path:
        with open(output_path, 'w', encoding='ascii', errors='replace') as f:
            f.write(markdown)
    
    return {
        'markdown': markdown,
        'metadata': metadata,
        'source_format': doc_type
    }
```

### Validazione Struttura
- [ ] Link validi e accessibili (solo testuali)
- [ ] Sintassi Markdown valida (test con parser)
- [ ] **Encoding ASCII verificato** (nessun carattere > 127)
- [ ] **Nessuna immagine presente** nel file MD
- [ ] **Frontespizio rimosso** (solo titolo principale)
- [ ] **Indice/TOC rimosso****testuale** informativo
- [ ] Tutte le sezioni principali preservate
- [ ] Tabelle convertite correttamente
- [ ] **Immagini completamente rimosse** (come richiesto)
- [ ] Formattazione significativa mantenuta (grassetto, corsivo, liste)
- [ ] Caratteri speciali convertiti in ASCII equivalente
- [ ] Sintassi Markdown valida (test con parser)

### Completezza Contenuto

- [ ] **Frontespizio completamente ripulito** (solo titolo)
- [ ] **Indice/TOC eliminato**
- [ ] **Caratteri non-ASCII convertiti** (es: " a \", - a -)
- [ ] Spazi bianchi normalizzati
- [ ] Nessun artefatto di conversione
- [ ] **Solo caratteri ASCII (0-127)** nel file finalte
- [ ] Immagini referenziate o estratte
- [ ] Formattazione significativa mantenuta

### Pulizia

- [ ] Nessun header/footer ripetitivo
- [ ] Watermark rimossi
- [ ] Caratteri speciali normalizzati
- [ ] Spazi bianchi normalizzati
- [ ] Nessun artefatto di conversione

## Error Handling

### Errori Comuni

#### File Corrotto
```python
try:
    doc = Document(docx_path)
except Exception as e:
    raise ValueError(f"File DOCX corrotto: {e}")
```

#### PDF Criptato/Protetto
```python
import PyPDF2

try:
    with open(pdf_path, 'rb') as f:
        reader = PyPDF2.PdfReader(f)
        if reader.is_encrypted:
            # Richiedi password o segnala errore
            raise ValueError("PDF protetto da password")
except Exception as e:
    logger.error(f"Errore lettura PDF: {e}")
```

#### Codifica Caratteri
```python
# Prova multiple codifiche
for encoding in ['utf-8', 'latin-1', 'cp1252']:
    try:
        with open(file_path, 'r', encoding=encoding) as f:
            content = f.read()
        break
    except UnicodeDecodeError:
        continue
```

### Fallback Strategy

1. **Conversione Primaria Fallita** ? Prova metodo alternativo (es: Pandoc)
2. **Estrazione Tabelle Impossibile** ? Segnala e procedi con testo
3. **OCR Necessario** ? Usa tesseract se disponibile
4. **Formato Non Riconosciuto** ? Tentativo conversione via LibreOffice

## Output Format

### Markdown File

```markdown
---
source: document.docx
format: docx
converted: 2026-02-10
title: Document Title
author: Author Name
encoding: ASCII
---

# Document Title

## Introduction

Lorem ipsum dolor sit amet...

### Subsection

- Item 1
- Item 2
- Item 3

## Main Content

| Column 1 | Column 2 | Column 3 |
|----------|----------|----------|
| Data 1   | Data 2   | Data 3   |

**Important note**: This is highlighted.

## Conclusion

Final thoughts...
```

### Metadata JSON

```json
{
  "source_file": "document.docx",
  "source_format": "docx",
  "output_file": "document.md",
  "conversion": {
    "date": "2026-02-10T10:30:00Z",
    "tool": "document-converter-skill",
    "version": "1.0",
    "method": "python-docx + ASCII normalization",
    "encoding": "ASCII"
  },
  "document": {
    "title": "Document Title",
    "author": "Author Name",
    "creation_date": "2025-01-15",
    "modification_date": "2025-02-10",
    "page_count": 42,
    "word_count": 8543,
    "language": "it"
  },
  "content": {
    "headings_count": 15,
    "tables_count": 3,
    "images_count": 0,
    "lists_count": 8,
    "links_count": 12
  },
  "quality": {
    "markdown_valid": true,
    "content_complete": true,
    "ascii_only": true,
    "images_removed": true,
    "frontmatter_cleaned": true,
    "toc_removed": true,
    "structure_preserved": true
  }
}
```

## Integration with RAG Pipeline

### With Document Normalizer Agent
Questo skill può essere invocato dal [Document Normalizer Agent](../../agents/document-normalizer.agent.md) per la conversione effettiva dei file.

### Workflow
```
Input Document (DOC/DOCX/PDF)
    ?
Document Converter Skill
    ?
Markdown + Metadata
    ?
Semantic Enricher Agent
    ?
RAG-ready Content
```

## Examples

### Esempio 1: Conversione Semplice

**Input:**
```
document.docx
```

**Command:**
```python
result = document_to_markdown('document.docx', 'output.md')
```

**Output:**
- `output.md` - Documento convertito in ASCII puro
- Metadata JSON con statistiche
- **Nessuna immagine** estratta
- Frontespizio e indice rimossi

### Esempio 2: Conversione file DOC Legacy

**Input:**
```
old_document.doc
```

**Command:**
```python
result = document_to_markdown(
    'old_document.doc',
    'output.md'
)
# Il file .doc viene automaticamente convertito in .docx
# poi in markdown ASCII
```

**Output:**
- `output.md` - Documento convertito in ASCII
- Conversione intermedia DOC->DOCX->MD
- **Nessuna immagine** inclusa

### Esempio 3: Batch Conversion

```python
import glob

docs = glob.glob('documents/*.docx') + glob.glob('documents/*.pdf') + glob.glob('documents/*.doc')

for doc in docs:
    output = doc.replace('.docx', '.md').replace('.pdf', '.md').replace('.doc', '.md')
    try:
        result = document_to_markdown(doc, output, clean=True)
        print(f"OK {doc} -> {output}")
        print(f"  - Encoding: ASCII")
        print(f"  - Immagini: rimosse")
    except Exception as e:
        print(f"ERRORE {doc}: {e}")
```

## Best Practices

1. **Conversione DOC->DOCX**: File .doc DEVONO essere convertiti in .docx prima di MD
2. **Encoding ASCII Strict**: Usare solo caratteri ASCII (0-127), convertire tutto il resto
3. **Rimozione Immagini**: TUTTE le immagini, diagrammi, grafici vanno rimossi
4. **Pulizia Frontespizio**: Mantenere solo il titolo principale, eliminare tutto il resto
5. **Rimozione Indice**: TOC e indici automatici vanno sempre eliminati
6. **Validazione Input**: Verifica sempre che il file esista e sia accessibile
7. **Gestione Memoria**: Per PDF grandi, processa pagina per pagina
8. **Preservazione Struttura Testuale**: Mantieni la gerarchia semantica originale
9. **Metadata Completi**: Includi sempre metadata per tracciabilità
10. **Markdown Ben Strutturato**: Gerarchia corretta, sintassi pulita, leggibilità ottimale
11. **Testing**: Testa con campioni di documenti reali del dominio
12. **Logging**: Registra warning per elementi non convertibili
13. **Versioning**: Traccia la versione dello skill usata per la conversione

## References

- [Pandoc Documentation](https://pandoc.org/MANUAL.html)
- [python-docx Documentation](https://python-docx.readthedocs.io/)
- [pdfplumber Documentation](https://github.com/jsvine/pdfplumber)
- [Markdown Specification](https://spec.commonmark.org/)
- [Document Normalizer Agent](../../agents/document-normalizer.agent.md)
