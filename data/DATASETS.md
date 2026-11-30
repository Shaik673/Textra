# Textra NLP Studio — Datasets & Benchmark Directory

This guide details the evaluation and benchmark datasets curated for **Textra**, available in **CSV**, **JSON**, and raw benchmark formats, mapped both to the **Smart India Hackathon Problem Statement (SIH260154 — Gen AI Platform for Automated Content Transformation / NTRO)** and to the **9 Core Neural Linguistic Capabilities** built into the workbench.

---

## 1. Ready-to-Use Local CSV & JSON Datasets
All files are saved locally in [`data/csv_json_formats/`](./csv_json_formats/):

| Dataset (CSV & JSON) | Format | Size / Rows | Primary Columns / Schema |
| :--- | :--- | :--- | :--- |
| [`summarization_and_transformation.csv`](./csv_json_formats/summarization_and_transformation.csv)<br>[`summarization_and_transformation.json`](./csv_json_formats/summarization_and_transformation.json) | **CSV / JSON** | 5 long-form technical reports | `id`, `domain`, `title`, `document_text`, `executive_summary`, `key_takeaways`, `word_count` |
| [`named_entity_recognition.csv`](./csv_json_formats/named_entity_recognition.csv)<br>[`named_entity_recognition.json`](./csv_json_formats/named_entity_recognition.json) | **CSV / JSON** | 500 gold annotated sentences | `sentence_id`, `sentence`, `entity_count`, `entities_json`, `persons`, `organizations`, `locations`, `token_count` |
| [`sentiment_analysis.csv`](./csv_json_formats/sentiment_analysis.csv)<br>[`sentiment_analysis.json`](./csv_json_formats/sentiment_analysis.json) | **CSV / JSON** | 500 benchmark sentences | `id`, `sentence`, `sentiment_label` (`Positive`/`Negative`), `label_code` (`1`/`0`) |
| [`universal_dependencies_pos.csv`](./csv_json_formats/universal_dependencies_pos.csv)<br>[`universal_dependencies_pos.json`](./csv_json_formats/universal_dependencies_pos.json) | **CSV / JSON** | 2,202 token relations across 100 sentences | `sentence_id`, `token_id`, `word`, `lemma`, `universal_pos`, `penn_pos`, `head_token_id`, `dependency_relation` |
| [`openie_fact_triplets.csv`](./csv_json_formats/openie_fact_triplets.csv)<br>[`openie_fact_triplets.json`](./csv_json_formats/openie_fact_triplets.json) | **CSV / JSON** | Relational facts | `id`, `sentence`, `subject`, `relation`, `object`, `modifier`, `confidence` |

---

## 2. Direct Download Links for External CSV & JSON Datasets

### A. Summarization & Content Transformation (Kaggle & Hugging Face)
1. **News Summary Dataset (CSV)** — 98,000 articles with human summaries:
   - Direct Kaggle Link: [https://www.kaggle.com/datasets/sunnysai123456/news-summary](https://www.kaggle.com/datasets/sunnysai123456/news-summary)
   - Columns: `author`, `date`, `headlines`, `read_more`, `text`, `ctext` (complete raw text).
2. **BBC News Articles and Summaries (CSV)** — 2,225 multi-category articles and gold summaries:
   - Direct Kaggle Link: [https://www.kaggle.com/datasets/pariza/bbc-news-summary](https://www.kaggle.com/datasets/pariza/bbc-news-summary)
   - Categories: `business`, `entertainment`, `politics`, `sport`, `tech`.
3. **BillSum (JSON)** — 23,000 legislative bills with executive summaries:
   - Direct Hugging Face Link: [https://huggingface.co/datasets/billsum](https://huggingface.co/datasets/billsum)
4. **GovReport (JSON)** — 19,000 long-form defense and GAO intelligence reports:
   - Direct Hugging Face Link: [https://huggingface.co/datasets/ccdv/govreport-summarization](https://huggingface.co/datasets/ccdv/govreport-summarization)
5. **Multi-News (JSON / Text)** — Multi-source cross-document synthesis:
   - Direct Hugging Face Link: [https://huggingface.co/datasets/multi_news](https://huggingface.co/datasets/multi_news)

### B. Named Entity Recognition (NER)
1. **CoNLL-2003 NER (CSV & JSON)**:
   - Kaggle CSV: [https://www.kaggle.com/datasets/alaakhaled/conll003-englishversion](https://www.kaggle.com/datasets/alaakhaled/conll003-englishversion)
   - Hugging Face: [https://huggingface.co/datasets/conll2003](https://huggingface.co/datasets/conll2003)
2. **Entity Annotations Corpus (GMB) (CSV)** — 47,000 sentences with 1.3 million tokens:
   - Direct Kaggle Link: [https://www.kaggle.com/datasets/namanj27/ner-dataset](https://www.kaggle.com/datasets/namanj27/ner-dataset)
   - Columns: `Sentence #`, `Word`, `POS`, `Tag` (GEO, ORG, PER, GPE, TIM, ART, NAT).

### C. Sentiment Analysis
1. **IMDB 50K Movie Reviews (CSV)**:
   - Direct Kaggle Link: [https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews](https://www.kaggle.com/datasets/lakshmi25npathi/imdb-dataset-of-50k-movie-reviews)
   - Columns: `review`, `sentiment` (`positive` / `negative`).
2. **Stanford Sentiment Treebank (SST-2) (CSV / TSV)**:
   - Hugging Face: [https://huggingface.co/datasets/stanfordnlp/sst2](https://huggingface.co/datasets/stanfordnlp/sst2)

### D. Universal Dependencies & Constituency Trees
1. **Universal Dependencies EWT & GUM (JSON / CoNLL-U)**:
   - UD English EWT GitHub: [https://github.com/UniversalDependencies/UD_English-EWT](https://github.com/UniversalDependencies/UD_English-EWT)
   - UD English GUM GitHub: [https://github.com/UniversalDependencies/UD_English-GUM](https://github.com/UniversalDependencies/UD_English-GUM)

---

## 3. How to Load and Inspect Locally in Python / Pandas

```python
import pandas as pd
import json

# 1. Load Content Transformation Dataset (CSV)
df_summary = pd.read_csv("textra/data/csv_json_formats/summarization_and_transformation.csv")
print(df_summary[["title", "domain", "word_count"]])

# 2. Load Named Entity Recognition (NER) Dataset (CSV)
df_ner = pd.read_csv("textra/data/csv_json_formats/named_entity_recognition.csv")
print(df_ner[["sentence", "persons", "organizations", "locations"]].head())

# 3. Load Universal Dependencies & POS (JSON)
with open("textra/data/csv_json_formats/universal_dependencies_pos.json", "r", encoding="utf-8") as f:
    ud_data = json.load(f)
print("First sentence:", ud_data[0]["text"])
print("First token POS:", ud_data[0]["tokens"][0]["upos"])
```
