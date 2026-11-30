# Textra NLP Studio — Datasets & Benchmark Directory

This guide details the evaluation and benchmark datasets curated for **Textra**, mapped both to the **Smart India Hackathon Problem Statement (SIH260154 — Gen AI Platform for Automated Content Transformation / NTRO)** and to the **9 Core Neural Linguistic Capabilities** built into the workbench.

---

## 1. Generative AI & Content Transformation Datasets
*(Mapped to SIH260154: Strategic Synthesis, Multi-Domain Defense Reports, Automated Summarization)*

| Dataset | Domain & Description | Format / Size | Hugging Face / Download Link |
| :--- | :--- | :--- | :--- |
| **GovReport** | Long-form technical, defense, and policy reports from the U.S. GAO and CRS paired with expert executive summaries. Ideal for NTRO-style report synthesis. | Text / JSON (19k documents) | [ccdv/govreport-summarization](https://huggingface.co/datasets/ccdv/govreport-summarization) |
| **BillSum** | Dense legislative and regulatory texts paired with human-written executive briefings. | Text / JSON (23k bills) | [billsum](https://huggingface.co/datasets/billsum) |
| **Multi-News** | Multi-source document synthesis from 2–10 related articles into coherent structured summaries. | Multi-Document Text (56k pairs) | [multi_news](https://huggingface.co/datasets/multi_news) |
| **CNN / DailyMail** | Standard gold-standard benchmark for news and narrative abstractive summarization. | Stories & Highlights (311k articles) | [cnn_dailymail](https://huggingface.co/datasets/cnn_dailymail) |
| **ArXiv & PubMed** | Long academic research papers with structured sections, methodology, and abstracts. | Academic Text (330k papers) | [ccdv/arxiv-summarization](https://huggingface.co/datasets/ccdv/arxiv-summarization) |
| **QMSum** | Query-based multi-domain meeting transcripts and briefings. | Dialogue / Transcripts (1.8k meetings) | [psun/qmsum](https://huggingface.co/datasets/psun/qmsum) |

---

## 2. Linguistic NLP Benchmarks (Textra's 9 Engine Modules)

### A. Named Entity Recognition (NER)
- **CoNLL-2003 (Gold Benchmark)**: Standard 4-class entity tagging (`PERSON`, `ORG`, `LOC`, `MISC`).
  - *Download*: Already downloaded to `data/benchmarks/conll2003_test.txt`
  - *Hugging Face*: [conll2003](https://huggingface.co/datasets/conll2003)
- **OntoNotes 5.0 (CoNLL-2012)**: 18-class entity types matching Stanza’s deep learning pipeline.
  - *Hugging Face*: [tner/ontonotes5](https://huggingface.co/datasets/tner/ontonotes5)
- **Few-NERD**: Fine-grained dataset with 66 entity subtypes across 8 supercategories.
  - *Hugging Face*: [DFKI-SLT/few-nerd](https://huggingface.co/datasets/DFKI-SLT/few-nerd)

### B. Universal Dependencies & POS Tagging
- **Universal Dependencies English-EWT**: Gold standard universal dependency treebank (POS, lemmas, grammatical relations).
  - *Download*: Already downloaded to `data/benchmarks/en_ewt-ud-test.conllu`
  - *Repository*: [UD_English-EWT GitHub](https://github.com/UniversalDependencies/UD_English-EWT)
- **UD English-GUM (Georgetown Multilayer Corpus)**: Covers spoken, academic, news, and interview registers with full dependency and constituency parses.
  - *Repository*: [UD_English-GUM GitHub](https://github.com/UniversalDependencies/UD_English-GUM)

### C. Constituency Parsing
- **Penn Treebank (PTB WSJ Section 23)**: Classical benchmark for hierarchical phrase structure trees.
  - *Official Reference*: [LDC Catalog LDC99T42](https://catalog.ldc.upenn.edu/LDC99T42)
  - *Open Alternative*: [UD English-GUM Constituency](https://github.com/UniversalDependencies/UD_English-GUM)

### D. Sentiment Analysis
- **Stanford Sentiment Treebank (SST-2 / SST-5)**: Fine-grained recursive treebank sentiment dataset.
  - *Download*: Already downloaded to `data/benchmarks/sst2_test.tsv`
  - *Hugging Face*: [stanfordnlp/sst2](https://huggingface.co/datasets/stanfordnlp/sst2)
  - *Stanford NLP Lab*: [SST Project Page](https://nlp.stanford.edu/sentiment/treebank.html)

### E. Coreference Resolution
- **CoNLL-2012 Shared Task (OntoNotes Coreference)**: Standard benchmark for pronoun and cross-mention clustering.
  - *Official Site*: [CoNLL-2012 Shared Task](https://conll.cemantix.org/2012/data.html)
- **GAP (Gender-Balanced Coreference)**: Pronoun resolution corpus designed by Google Research.
  - *Hugging Face*: [google-research-datasets/gap](https://huggingface.co/datasets/google-research-datasets/gap)
- **PreCo**: Large-scale dataset for coreference resolution with 38k documents.
  - *Official Site*: [PreCo Corpus](https://preschool-lab.github.io/PreCo.html)

### F. Open Information Extraction (Open IE)
- **CaRB (Crowdsourced Open IE Benchmark)**: Evaluates Subject-Predicate-Object semantic triplets.
  - *GitHub*: [dair-iitd/CaRB](https://github.com/dair-iitd/CaRB)
- **LSOIE**: Large-Scale Open Information Extraction corpus derived from QA-SRL.
  - *GitHub*: [yangtianrui95/LSOIE](https://github.com/yangtianrui95/LSOIE)

---

## 3. Document Ingestion & OCR Testing Datasets
*(Testing PDF, DOCX, TXT, and OCR Image extraction in Textra)*

- **DocVQA**: Real scanned PDF documents, memos, and multi-column forms for OCR robustness.
  - *Hugging Face*: [lmms-lab/DocVQA](https://huggingface.co/datasets/lmms-lab/DocVQA)
- **CORD (Consolidated Receipt Dataset for OCR)**:
  - *Hugging Face*: [naver-clova-ix/cord-v2](https://huggingface.co/datasets/naver-clova-ix/cord-v2)
- **U.S. Congressional Research Service (CRS) Reports**: Real public-domain defense and intelligence policy PDFs.
  - *Official Portal*: [CRS Reports Public Directory](https://crsreports.congress.gov/)

---

## 4. In-Project Ready-to-Test Files

You can immediately copy and paste or upload these files to test all 10 annotators and the AI Summarizer in Textra Studio:

- `textra/data/sample_documents/defense_technical_brief.txt` — NTRO-themed intelligence briefing.
- `textra/data/sample_documents/research_abstract_ai.txt` — NLP & AI academic abstract.
- `textra/data/sample_documents/policy_summary.md` — Structured policy brief in Markdown format.

---

## 5. Downloading More Datasets with 1 Command

Run the included automated downloader script from the project root:

```bash
# Download all core benchmark splits:
python textra/data/download_benchmarks.py --all

# Download only specific task splits:
python textra/data/download_benchmarks.py --ner
python textra/data/download_benchmarks.py --ud
python textra/data/download_benchmarks.py --sentiment
```
