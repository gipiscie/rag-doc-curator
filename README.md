# RAG Document Curator – Copilot Agents

Questo repository contiene un set di **Custom GitHub Copilot Agents** progettati per il preprocessing documentale di sistemi **RAG (Retrieval Augmented Generation)**.

## Obiettivo
Migliorare la qualità delle risposte LLM intervenendo **prima** dell'embedding:
- documenti più chiari
- chunk semanticamente coerenti
- FAQ e executive summary indicizzabili
- workflow di approvazione controllato

---

## Requisiti
- VS Code
- GitHub Copilot attivo
- Copilot Chat abilitato
- Supporto Custom Agents (.agent.md)

---

## Come usare gli agenti in VS Code

1. Apri la repo in VS Code
2. Assicurati che la cartella `agents/` sia visibile
3. Apri Copilot Chat
4. Richiama l'agente desiderato con comandi tipo:
   - "Usa RAG Knowledge Curator su questo documento"
   - "Passa questo file al Document Normalizer"
   - "Genera FAQ con FAQ Generator"

Copilot userà automaticamente il contenuto del file `.agent.md`.

---

## Workflow consigliato

1. **Normalizer**
   - Converte documenti raw in Markdown
2. **Semantic Enricher**
   - Rende il contenuto autosufficiente
3. **Executive Summary Generator**
4. **FAQ Generator**
5. **Chunking Specialist**
6. **QA Gatekeeper**
7. **Review Assistant**
8. **Vector Exporter**

Solo i contenuti `approved` vanno nel vector store.

---

## Best Practices

- Non indicizzare documenti non revisionati
- Preferire FAQ a testi lunghi per il retrieval
- Versionare i documenti approvati
- Ricalcolare embedding solo se cambia il contenuto semantico

---

## Risultati Attesi

- Migliore precisione del retrieval
- Riduzione delle hallucination
- Risposte più contestualizzate e verificabili
- Knowledge base manutenibile nel tempo

---

## Struttura della Repository

```
rag-doc-curator/
?
?? agents/
?   ?? rag-knowledge-curator.agent.md
?   ?? document-normalizer.agent.md
?   ?? semantic-enricher.agent.md
?   ?? executive-summary.agent.md
?   ?? faq-generator.agent.md
?   ?? chunking-specialist.agent.md
?   ?? qa-gatekeeper.agent.md
?   ?? review-assistant.agent.md
?   ?? vector-exporter.agent.md
?
?? README.md
```

---

## Gli Agenti

### ?? RAG Knowledge Curator (Orchestrator)
Coordina l'intera pipeline di preprocessing, assicurando che ogni documento passi attraverso tutti gli agenti necessari in sequenza.

### ?? Document Normalizer
Converte documenti di vari formati (PDF, DOCX, PPTX, HTML, VTT) in Markdown strutturato.

### ?? Semantic Enricher
Espande acronimi, risolve riferimenti impliciti e standardizza la terminologia per rendere i documenti autosufficienti.

### ?? Executive Summary Generator
Crea sintesi concise (5-10 frasi) ad alta densità informativa, ottimizzate per il retrieval.

### ?? FAQ Generator
Genera 5-15 domande frequenti con risposte complete, basate su query realistiche degli utenti.

### ?? Chunking Specialist
Suddivide i documenti in chunk semanticamente coerenti (300-600 token) ottimizzati per embedding vettoriali.

### ?? QA Gatekeeper
Valuta la qualità dei chunk e blocca contenuti incompleti o ambigui che potrebbero danneggiare il retrieval.

### ?? Review Assistant
Supporta la revisione umana gestendo gli stati del documento (draft, processed, reviewed, approved, rejected).

### ?? Vector Exporter
Prepara i contenuti approvati per l'ingestion nel database vettoriale (pgvector) con metadata completi.
