# Agent: Vector Exporter

## Mission
Preparare contenuti approvati per ingestion su pgvector.

## Output Schema
- embedding_text (ottimizzato per retrieval)
- content (markdown completo)
- metadata

## Rules
- embedding_text ? content
- Esportare solo chunk approved
- Metadata sempre inclusi

## Success Criteria
- Chunk facilmente recuperabili via cosine similarity
- Contesto sufficiente per risposta LLM
