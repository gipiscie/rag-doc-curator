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
2. Assicurati che la cartella `.github/agents/` sia visibile
3. Apri Copilot Chat
4. Richiama l'agente desiderato con comandi specifici

### Utilizzo dell'Orchestratore Completo

Per processare documenti attraverso l'intero workflow (normalizzazione + arricchimento + executive summary + FAQ + chunking), utilizza il **Complete Document Pipeline Orchestrator**:

**Prompt minimo richiesto:**
```
@Complete Document Pipeline Orchestrator processa i documenti nella cartella Input attraverso l'intero workflow fino alla cartella Final
```

**Considerazioni importanti:**
- Il prompt deve specificare esplicitamente che l'**intero workflow** deve essere eseguito
- L'orchestratore eseguirà automaticamente tutti gli stage in sequenza: Input ? Stage1 ? Stage2 ? Stage3 ? Final
- Ogni stage invoca un agente specializzato
- Il workflow completo è l'unico modo per garantire documenti RAG-ready completi

**Altri esempi di prompt:**
```
@Complete Document Pipeline Orchestrator esegui l'intero workflow sul documento Input/AF_Billing.docx
```

```
@Complete Document Pipeline Orchestrator processa tutti i file DOCX in Input attraverso tutti gli stage fino a Final
```

### Utilizzo di Agenti Singoli

Per operazioni specifiche su un singolo stage, puoi invocare direttamente gli agenti specializzati:
- `@document-normalizer` - Converte documenti raw in Markdown (Input ? Stage1)
- `@semantic-enricher` - Arricchisce semanticamente i documenti (Stage1 ? Stage2)
- `@executive-summary` - Genera executive summary (Stage2 ? Stage3)
- `@faq-generator` - Genera FAQ (Stage3 ? Final)
- `@chunking-specialist` - Ottimizza chunking per RAG (Final ? Final)

Copilot userà automaticamente il contenuto del file `.agent.md` corrispondente.

---

## Workflow consigliato

### Workflow Automatico Completo (Orchestrato)

Utilizza il **Complete Document Pipeline Orchestrator** per eseguire automaticamente l'intero workflow:

```
Input ? Stage1 ? Stage2 ? Stage3 ? Final
```

**Stage di elaborazione:**

1. **Stage1: Document Normalizer**
   - Converte documenti raw (DOCX, DOC, PDF) in Markdown strutturato
   - Output: `Stage1/*.md`

2. **Stage2: Semantic Enricher**
   - Arricchisce semanticamente con glossari, metadata, espansione acronimi
   - Output: `Stage2/*.md`

3. **Stage3: Executive Summary Generator**
   - Genera executive summary ad alta densità informativa
   - Output: `Stage3/*.md`

4. **Final: FAQ Generator**
   - Genera FAQ basate su query realistiche
   - Output: `Final/*.md`

5. **Final: Chunking Specialist**
   - Ottimizza chunking per sistemi RAG
   - Output: `Final/*_chunks.json`

### Workflow Manuale (Stage Singoli)

Per controllo granulare, invoca gli agenti singolarmente:

6. **QA Gatekeeper** - Valida qualità e completezza
7. **Review Assistant** - Revisione umana con stati (draft/approved/rejected)
8. **Vector Exporter** - Prepara per ingestion nel vector store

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
??? .github/
?   ??? agents/
?   ?   ??? fromDocxtoCompleteMD.agent.md (Complete Document Pipeline Orchestrator)
?   ?   ??? rag-knowledge-curator.agent.md
?   ?   ??? document-normalizer.agent.md
?   ?   ??? semantic-enricher.agent.md
?   ?   ??? executive-summary.agent.md
?   ?   ??? faq-generator.agent.md
?   ?   ??? chunking-specialist.agent.md
?   ?   ??? qa-gatekeeper.agent.md
?   ?   ??? review-assistant.agent.md
?   ?   ??? vector-exporter.agent.md
?   ??? skills/
?       ??? document-converter/
?           ??? SKILL.md
?
??? Input/ (documenti sorgente)
??? Stage1/ (documenti normalizzati)
??? Stage2/ (documenti arricchiti)
??? Stage3/ (documenti con executive summary)
??? Final/ (documenti completi RAG-ready)
??? Output/ (report e log)
?
??? convert_documents.py (utility script)
??? convert_doc_to_docx.vbs
??? README.md
```

---

## Gli Agenti

### ?? Complete Document Pipeline Orchestrator
Orchestra l'intero workflow di trasformazione documenti attraverso stage multipli (Input ? Stage1 ? Stage2 ? Stage3 ? Final). Coordina in sequenza Document Normalizer, Semantic Enricher, Executive Summary Generator, FAQ Generator e Chunking Specialist. **Richiede un prompt esplicito che specifichi l'esecuzione dell'intero workflow.**

### ?? RAG Knowledge Curator (Legacy Orchestrator)
Orchestra una pipeline di preprocessing più generica.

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
