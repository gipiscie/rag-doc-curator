---
tools:
  - json_exporter
  - pgvector_formatter
  - metadata_serializer
handoff: []
---

# Vector Exporter

## Overview

Preparare i contenuti approvati per l'ingestion in pgvector, ottimizzando per embedding vettoriali e retrieval via cosine similarity.

## Responsibilities

- Filtrare ed esportare solo chunk `approved`
- Generare `embedding_text` ottimizzato per similarità vettoriale
- Formattare output per compatibilità con pgvector
- Serializzare metadata in formato JSON
- Validare schema di output prima dell'export
- Generare statistiche di export

## Rules & Constraints

- **Solo chunk approved**: escludere tutto ciò che non ha stato `approved`
- **embedding_text ? content**: ottimizzare separatamente per retrieval
- **Metadata obbligatori**: sempre inclusi, mai null
- **Schema validation**: validare ogni record prima dell'export
- **Idempotenza**: re-export deve produrre stesso risultato

### Ottimizzazione embedding_text:
- Includere contesto artificiale in testa
- Mantenere keywords e terminologia chiave
- Rimuovere markdown formatting eccessivo
- Preservare nomi, valori, esempi

## Input

- Array di chunk con stato `approved`
- Document metadata
- Review decision record

## Output

**JSONL per pgvector ingestion:**

```jsonl
{"id":"doc-001-chunk-001","embedding_text":"[Contesto: Autenticazione - Setup OAuth2] Per configurare OAuth2 nella tua applicazione, devi prima registrare un client OAuth2 nel portale developer. Il client_id e client_secret verranno usati per autenticare le richieste. Endpoint di autorizzazione: /oauth/authorize. Scope richiesti: openid profile email.","content":"## Setup OAuth2\n\nPer configurare OAuth2:\n\n1. Registra client OAuth2\n2. Ottieni `client_id` e `client_secret`\n3. Configura endpoint: `/oauth/authorize`\n4. Scope: `openid profile email`","metadata":{"parent_document":"oauth-guide.md","section_path":"Autenticazione > Setup OAuth2","intent":"how-to","audience":"developers","token_count":450,"chunk_type":"procedural","source_type":"markdown","language":"it","version":"1.0","export_date":"2026-02-10T10:30:00Z"}}
```

**Schema per ogni record:**

```typescript
interface VectorRecord {
  id: string;                    // chunk_id univoco
  embedding_text: string;        // ottimizzato per embedding
  content: string;               // markdown originale del chunk
  metadata: {
    // Document context
    parent_document: string;
    section_path: string;
    
    // Chunk classification
    intent: 'how-to' | 'reference' | 'concept' | 'faq' | 'summary';
    chunk_type: 'procedural' | 'conceptual' | 'reference' | 'faq';
    audience: string;
    
    // Technical metadata
    token_count: number;
    source_type: string;
    language: string;
    version: string;
    export_date: string;          // ISO 8601
    
    // Optional
    tags?: string[];
    related_chunks?: string[];
  };
}
```

**Export Statistics:**

```json
{
  "export_id": "export-2026-02-10-001",
  "timestamp": "2026-02-10T10:30:00Z",
  "document": "oauth-guide.md",
  "total_chunks_processed": 24,
  "chunks_approved": 20,
  "chunks_exported": 20,
  "chunks_excluded": 4,
  "avg_chunk_size": 425,
  "intents": {
    "how-to": 12,
    "reference": 5,
    "concept": 2,
    "faq": 1
  },
  "output_file": "exports/oauth-guide_2026-02-10.jsonl"
}
```

## Quality Criteria

### Per ogni chunk esportato:
- `embedding_text` ottimizzato e self-contained
- `content` preserva formattazione originale
- Tutti i metadata obbligatori presenti
- Schema validato

### Per l'export completo:
- Solo chunk approved inclusi
- JSONL valido e parsable
- Statistiche accurate
- File naming consistente

## Success Criteria

? **Retrieval Quality:**
- Chunk facilmente recuperabili via cosine similarity
- embedding_text cattura semantic intent
- Metadata supportano filtering efficace

? **LLM Response:**
- Contesto sufficiente per risposta accurata
- Chunk self-contained
- Nessuna informazione incompleta

? **Sistema:**
- Export idempotente
- Schema sempre valido
- Tracciabilità completa

## Handoff

**FINE PIPELINE** - Nessun handoff successivo. I chunk sono pronti per l'ingestion in pgvector.
