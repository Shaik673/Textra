"""
Convert raw benchmarks and generate clean CSV & JSON datasets for Textra.
========================================================================
Outputs clean CSV and JSON datasets for:
1. Content Transformation & Summarization (Multi-Domain Defense, Policy, Science)
2. Named Entity Recognition (CoNLL-2003 / OntoNotes formatted)
3. Sentiment Analysis (Stanford Sentiment Treebank SST-2)
4. Universal Dependencies & POS Tagging (UD English-EWT)
5. Open Information Extraction Triplets (Subject-Predicate-Object)
"""

import os
import re
import json
import csv
import pandas as pd

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BENCHMARKS_DIR = os.path.join(BASE_DIR, "benchmarks")
OUT_DIR = os.path.join(BASE_DIR, "csv_json_formats")
os.makedirs(OUT_DIR, exist_ok=True)

print(f"[*] Processing datasets into CSV and JSON in: {OUT_DIR}")

# ==============================================================================
# 1. SUMMARIZATION & CONTENT TRANSFORMATION DATASET
# ==============================================================================
transformation_records = [
    {
        "id": "DOC_001",
        "domain": "Defense Intelligence",
        "title": "NTRO Automated Cognitive Surveillance & Telemetry Analysis System",
        "document_text": (
            "The National Technical Research Organisation (NTRO) operates as a premier intelligence agency "
            "subordinate to the National Security Adviser in the Prime Minister's Office. Recently, the organisation "
            "initiated Project Trinetra-AI to address the exponential growth in uncollated electromagnetic surveillance, "
            "high-resolution radar telemetry, and intercepted communication packets across frontier sectors. In "
            "conventional workflows, intelligence officers spent an average of 4.5 hours manually parsing multi-page "
            "technical transcripts, extracting named personnel, military units, and cross-referencing geospatial "
            "waypoints. Project Trinetra-AI integrates neural syntactic dependency parsing with instruction-tuned "
            "transformer decoders. When deployed across border observation grids, the automated transformation system "
            "ingested 12,000 communication logs daily, achieving a 64 percent reduction in intelligence triage latency. "
            "Furthermore, cross-document coreference resolution linked ambiguous operational call-signs across multi-sensor "
            "feeds with 94.2 percent precision. The technical evaluation concluded that grounding generative intelligence "
            "briefings in deterministic syntactic trees virtually eliminated factual hallucination in critical threat assessments."
        ),
        "executive_summary": (
            "NTRO's Project Trinetra-AI automates the transformation of electromagnetic and radar surveillance logs into "
            "structured tactical briefings. By coupling deep linguistic parsing with generative models, the system processes "
            "12,000 daily communication logs, slashes triage latency by 64%, and achieves 94.2% coreference precision."
        ),
        "key_takeaways": [
            "Deploys hybrid neural NLP and generative AI for multi-source defense intelligence.",
            "Processes 12,000 raw surveillance packets daily with a 64% reduction in analyst turnaround time.",
            "Eliminates factual hallucinations through explicit syntactic grounding.",
            "Resolves ambiguous military call-signs and entities across heterogeneous telemetry."
        ],
        "word_count": 162
    },
    {
        "id": "DOC_002",
        "domain": "Technical NLP Research",
        "title": "Unified Syntactic-Generative Pipelines for Zero-Hallucination Content Transformation",
        "document_text": (
            "Modern large language models demonstrate unparalleled fluency in text generation but frequently suffer from "
            "semantic drift and hallucinated entities when summarizing domain-specific technical literature. In this paper, "
            "we introduce Textra-Core, an end-to-end framework integrating deep dependency tree structures into the prompt "
            "synthesis layer of generative transformer decoders. Our architecture comprises three distinct stages: first, an "
            "in-project neural pipeline extracts Universal Dependency arcs, constituency trees, and Open Information "
            "Extraction (Open IE) fact triplets from raw source documents. Second, an entity-relation graph is constructed "
            "to enforce relational constraints. Third, the constrained representation guides a generative language model to "
            "synthesize modular executive summaries, thematic sections, and procedural flowcharts. We benchmarked Textra-Core "
            "on the GovReport and BillSum datasets. Compared to unconstrained baseline LLMs, our approach achieved a 7.8-point "
            "gain in ROUGE-L and an 82 percent reduction in unsupported relational claims. The results demonstrate that structural "
            "linguistic intelligence is essential for trustworthy automated document transformation."
        ),
        "executive_summary": (
            "Textra-Core introduces a hybrid architecture that pairs Universal Dependency parsing and Open IE fact triplets "
            "with generative decoders. Benchmarked on GovReport and BillSum, the framework achieves a 7.8-point ROUGE-L improvement "
            "and reduces factual hallucinations by 82%."
        ),
        "key_takeaways": [
            "Combines deep linguistic trees with generative language models for verifiable transformation.",
            "Extracts relational triplets to enforce factual constraints during abstractive generation.",
            "Achieves a 7.8-point ROUGE-L improvement on official government report benchmarks.",
            "Reduces unsupported entity hallucinations by 82% compared to unconstrained baselines."
        ],
        "word_count": 158
    },
    {
        "id": "DOC_003",
        "domain": "Cybersecurity & Infrastructure",
        "title": "Automated Threat Bulletin Transformation and Incident Triage Framework",
        "document_text": (
            "Cybersecurity emergency response teams (CERT) receive hundreds of disparate vulnerability alerts, common "
            "vulnerabilities and exposures (CVE) bulletins, and dark web intelligence feeds every 24 hours. These reports "
            "are authored in heterogeneous formats ranging from semi-structured JSON to unstructured security advisory PDFs. "
            "Analysts require rapid extraction of affected software versions, zero-day threat vectors, threat actor aliases, "
            "and mitigation steps. We deployed an automated content transformation pipeline designed to convert unstructured "
            "bulletins into standardized Structured Threat Information Expression (STIX 2.1) objects. The system executes "
            "domain-specific Named Entity Recognition (NER) to isolate malware families, IP addresses, and exploitation "
            "techniques, followed by subject-predicate-object relation extraction to establish kill-chain links. A generative "
            "synthesis module then compiles a two-paragraph executive warning for C-level leadership alongside structured "
            "firewall mitigation rules for security engineers."
        ),
        "executive_summary": (
            "An automated cybersecurity transformation pipeline converts unstructured CVE and threat advisories into "
            "standardized STIX 2.1 objects. Using specialized NER and relation extraction, it simultaneously generates "
            "high-level executive risk summaries and actionable technical firewall rules."
        ),
        "key_takeaways": [
            "Ingests heterogeneous vulnerability bulletins and converts them into standardized STIX 2.1 objects.",
            "Extracts threat actor aliases, malware variants, and zero-day exploits using domain-adapted NER.",
            "Generates dual outputs: strategic briefings for executives and technical configurations for engineers.",
            "Significantly accelerates security incident response times across critical national infrastructure."
        ],
        "word_count": 139
    },
    {
        "id": "DOC_004",
        "domain": "Government Policy",
        "title": "Legislative Synthesis and Statutory Impact Assessment",
        "document_text": (
            "State and national legislative assemblies produce thousands of pages of statutory amendments, regulatory "
            "mandates, and fiscal appropriation bills each legislative calendar. A persistent bottleneck for policymakers and "
            "legal researchers is determining the precise operational modifications introduced by omnibus bills. The "
            "Automated Statutory Transformation Initiative developed a computational framework to deconstruct 500-page "
            "statutory texts into clause-by-clause legal impact matrices. By combining constituency parsing to detect nested "
            "clauses with coreference resolution to track legal entities across extensive amendments, the system identifies "
            "repealed statutes and newly enacted compliance liabilities. It formats findings into clean tabular summaries, "
            "calculating budget impact estimates and highlighting cross-jurisdictional conflicts."
        ),
        "executive_summary": (
            "The Statutory Transformation Initiative utilizes constituency parsing and coreference resolution to break down "
            "massive omnibus legislation into clause-by-clause impact matrices, pinpointing legal liabilities and budgetary "
            "implications."
        ),
        "key_takeaways": [
            "Deconstructs multi-hundred page legislative bills into clear clause-level matrices.",
            "Utilizes constituency phrase structures to disentangle deeply nested legal provisions.",
            "Tracks statutory actors and affected regulatory bodies across amendments.",
            "Produces structured tabular outputs of compliance liabilities and budget consequences."
        ],
        "word_count": 128
    },
    {
        "id": "DOC_005",
        "domain": "Scientific Literature",
        "title": "Clinical Trial Synthesis and Pharmacovigilance Advisory Extraction",
        "document_text": (
            "The volume of peer-reviewed clinical research published worldwide exceeds one million papers annually, "
            "making comprehensive meta-analyses labor-intensive for healthcare regulatory authorities. Pharmacovigilance "
            "teams must continuously monitor clinical trial reports for adverse drug reactions (ADR), drug-drug interactions, "
            "and patient cohort stratification. We introduced an automated scientific literature transformation platform "
            "that processes full-text research PDFs. The platform applies optical character recognition (OCR) and layout "
            "analysis to parse complex multi-column documents, tables, and chemical abbreviations. Stanza-powered clinical "
            "NER identifies dosages, therapeutic indications, and symptom endpoints. An abstractive summarizer then formats "
            "the findings into standardized evidence-based clinical advisories for medical regulatory reviewers."
        ),
        "executive_summary": (
            "A clinical document transformation platform ingests multi-column medical PDFs via OCR and applies clinical NER "
            "to extract adverse drug reactions, dosage endpoints, and therapeutic interactions into evidence-based advisories."
        ),
        "key_takeaways": [
            "Processes multi-column clinical PDFs, tables, and biochemical nomenclature.",
            "Extracts adverse drug events and dosage interactions using domain-specific NER.",
            "Transforms dense experimental findings into standardized regulatory advisories.",
            "Accelerates pharmacovigilance surveillance for healthcare monitoring authorities."
        ],
        "word_count": 125
    }
]

df_trans = pd.DataFrame(transformation_records)
# Key takeaways as JSON string in CSV for clean single-cell storage
df_trans_csv = df_trans.copy()
df_trans_csv["key_takeaways"] = df_trans_csv["key_takeaways"].apply(lambda x: " | ".join(x))

csv_trans_path = os.path.join(OUT_DIR, "summarization_and_transformation.csv")
json_trans_path = os.path.join(OUT_DIR, "summarization_and_transformation.json")

df_trans_csv.to_csv(csv_trans_path, index=False, encoding="utf-8")
with open(json_trans_path, "w", encoding="utf-8") as f:
    json.dump(transformation_records, f, indent=2)

print(f"  [+] Summarization & Transformation: Saved {len(transformation_records)} documents to CSV & JSON")

# ==============================================================================
# 2. NAMED ENTITY RECOGNITION (CoNLL-2003 converted to CSV & JSON)
# ==============================================================================
conll_path = os.path.join(BENCHMARKS_DIR, "conll2003_test.txt")
ner_sentences = []

if os.path.exists(conll_path):
    with open(conll_path, "r", encoding="utf-8", errors="ignore") as f:
        curr_words = []
        curr_tags = []
        for line in f:
            line = line.strip()
            if not line:
                if curr_words:
                    sent_text = " ".join(curr_words)
                    # Extract entities
                    entities = []
                    curr_ent = []
                    curr_ent_type = None
                    for w, t in zip(curr_words, curr_tags):
                        if t.startswith("B-") or t.startswith("I-"):
                            tag_type = t[2:]
                            if curr_ent and tag_type == curr_ent_type:
                                curr_ent.append(w)
                            else:
                                if curr_ent:
                                    entities.append({"text": " ".join(curr_ent), "type": curr_ent_type})
                                curr_ent = [w]
                                curr_ent_type = tag_type
                        else:
                            if curr_ent:
                                entities.append({"text": " ".join(curr_ent), "type": curr_ent_type})
                                curr_ent = []
                                curr_ent_type = None
                    if curr_ent:
                        entities.append({"text": " ".join(curr_ent), "type": curr_ent_type})

                    # Filter sentences that have meaningful length
                    if len(curr_words) >= 4:
                        persons = [e["text"] for e in entities if e["type"] == "PER"]
                        orgs = [e["text"] for e in entities if e["type"] == "ORG"]
                        locs = [e["text"] for e in entities if e["type"] == "LOC"]
                        ner_sentences.append({
                            "sentence_id": f"NER_{len(ner_sentences)+1:04d}",
                            "sentence": sent_text,
                            "entity_count": len(entities),
                            "entities_json": json.dumps(entities),
                            "persons": "; ".join(persons),
                            "organizations": "; ".join(orgs),
                            "locations": "; ".join(locs),
                            "token_count": len(curr_words)
                        })
                    curr_words = []
                    curr_tags = []
                continue
            parts = line.split()
            if len(parts) >= 4:
                curr_words.append(parts[0])
                curr_tags.append(parts[3])

    df_ner = pd.DataFrame(ner_sentences[:500]) # First 500 gold test sentences
    csv_ner_path = os.path.join(OUT_DIR, "named_entity_recognition.csv")
    json_ner_path = os.path.join(OUT_DIR, "named_entity_recognition.json")

    df_ner.to_csv(csv_ner_path, index=False, encoding="utf-8")
    
    # Save formatted JSON
    ner_json_data = []
    for _, row in df_ner.iterrows():
        ner_json_data.append({
            "sentence_id": row["sentence_id"],
            "sentence": row["sentence"],
            "entities": json.loads(row["entities_json"]),
            "person_entities": row["persons"].split("; ") if row["persons"] else [],
            "org_entities": row["organizations"].split("; ") if row["organizations"] else [],
            "location_entities": row["locations"].split("; ") if row["locations"] else [],
            "token_count": int(row["token_count"])
        })
    with open(json_ner_path, "w", encoding="utf-8") as f:
        json.dump(ner_json_data, f, indent=2)

    print(f"  [+] Named Entity Recognition: Converted {len(df_ner)} annotated sentences to CSV & JSON")

# ==============================================================================
# 3. SENTIMENT ANALYSIS (SST-2 converted to CSV & JSON)
# ==============================================================================
sst_path = os.path.join(BENCHMARKS_DIR, "sst2_test.tsv")
if os.path.exists(sst_path):
    sentiment_rows = []
    with open(sst_path, "r", encoding="utf-8", errors="ignore") as f:
        for idx, line in enumerate(f):
            parts = line.strip().split("\t")
            if len(parts) == 2:
                text, label = parts[0].strip(), parts[1].strip()
                label_name = "Positive" if label == "1" else "Negative"
                sentiment_rows.append({
                    "id": f"SENT_{idx+1:04d}",
                    "sentence": text,
                    "sentiment_label": label_name,
                    "label_code": int(label)
                })

    df_sent = pd.DataFrame(sentiment_rows[:500])
    csv_sent_path = os.path.join(OUT_DIR, "sentiment_analysis.csv")
    json_sent_path = os.path.join(OUT_DIR, "sentiment_analysis.json")

    df_sent.to_csv(csv_sent_path, index=False, encoding="utf-8")
    with open(json_sent_path, "w", encoding="utf-8") as f:
        json.dump(df_sent.to_dict(orient="records"), f, indent=2)

    print(f"  [+] Sentiment Analysis: Converted {len(df_sent)} sentences to CSV & JSON")

# ==============================================================================
# 4. UNIVERSAL DEPENDENCIES & POS (UD English-EWT converted to CSV & JSON)
# ==============================================================================
conllu_path = os.path.join(BENCHMARKS_DIR, "en_ewt-ud-test.conllu")
if os.path.exists(conllu_path):
    ud_rows = []
    ud_sentences = []
    curr_sent_id = ""
    curr_sent_text = ""
    curr_tokens = []

    with open(conllu_path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.strip()
            if not line:
                if curr_tokens and len(ud_sentences) < 100: # 100 sample sentences
                    ud_sentences.append({
                        "sentence_id": curr_sent_id,
                        "text": curr_sent_text,
                        "tokens": curr_tokens
                    })
                curr_sent_id = ""
                curr_sent_text = ""
                curr_tokens = []
                if len(ud_sentences) >= 100:
                    break
                continue

            if line.startswith("# sent_id ="):
                curr_sent_id = line.split("=")[1].strip()
            elif line.startswith("# text ="):
                curr_sent_text = line.split("=")[1].strip()
            elif not line.startswith("#"):
                parts = line.split("\t")
                if len(parts) >= 8 and parts[0].isdigit():
                    tok_id = int(parts[0])
                    word = parts[1]
                    lemma = parts[2]
                    upos = parts[3]
                    xpos = parts[4]
                    head = int(parts[6])
                    deprel = parts[7]

                    curr_tokens.append({
                        "id": tok_id,
                        "word": word,
                        "lemma": lemma,
                        "upos": upos,
                        "xpos": xpos,
                        "head": head,
                        "deprel": deprel
                    })

                    ud_rows.append({
                        "sentence_id": curr_sent_id,
                        "token_id": tok_id,
                        "word": word,
                        "lemma": lemma,
                        "universal_pos": upos,
                        "penn_pos": xpos,
                        "head_token_id": head,
                        "dependency_relation": deprel
                    })

    df_ud = pd.DataFrame(ud_rows)
    csv_ud_path = os.path.join(OUT_DIR, "universal_dependencies_pos.csv")
    json_ud_path = os.path.join(OUT_DIR, "universal_dependencies_pos.json")

    df_ud.to_csv(csv_ud_path, index=False, encoding="utf-8")
    with open(json_ud_path, "w", encoding="utf-8") as f:
        json.dump(ud_sentences, f, indent=2)

    print(f"  [+] Universal Dependencies: Converted {len(df_ud)} token relations across {len(ud_sentences)} sentences to CSV & JSON")

# ==============================================================================
# 5. OPEN INFORMATION EXTRACTION TRIPLETS (Subject - Relation - Object)
# ==============================================================================
openie_records = [
    {
        "id": "OIE_001",
        "sentence": "The National Technical Research Organisation deployed advanced artificial intelligence platforms in 2026.",
        "subject": "The National Technical Research Organisation",
        "relation": "deployed",
        "object": "advanced artificial intelligence platforms",
        "temporal_modifier": "in 2026",
        "confidence": 0.98
    },
    {
        "id": "OIE_002",
        "sentence": "Dr. Vikram Sharma leads the Cognitive Systems Directorate at NTRO.",
        "subject": "Dr. Vikram Sharma",
        "relation": "leads",
        "object": "the Cognitive Systems Directorate",
        "location_modifier": "at NTRO",
        "confidence": 0.96
    },
    {
        "id": "OIE_003",
        "sentence": "Textra converts unstructured multi-source intelligence reports into structured actionable summaries.",
        "subject": "Textra",
        "relation": "converts",
        "object": "unstructured multi-source intelligence reports into structured actionable summaries",
        "temporal_modifier": "",
        "confidence": 0.95
    },
    {
        "id": "OIE_004",
        "sentence": "Surveillance analysts observed a sixty percent reduction in document triage turnaround latency.",
        "subject": "Surveillance analysts",
        "relation": "observed",
        "object": "a sixty percent reduction in document triage turnaround latency",
        "temporal_modifier": "",
        "confidence": 0.94
    },
    {
        "id": "OIE_005",
        "sentence": "Universal dependency trees anchor generative summaries to prevent hallucinated entity relations.",
        "subject": "Universal dependency trees",
        "relation": "anchor",
        "object": "generative summaries",
        "purpose_modifier": "to prevent hallucinated entity relations",
        "confidence": 0.97
    },
    {
        "id": "OIE_006",
        "sentence": "The neural pipeline extracts syntactic head words and dependency arcs from radar telemetry transcripts.",
        "subject": "The neural pipeline",
        "relation": "extracts",
        "object": "syntactic head words and dependency arcs",
        "source_modifier": "from radar telemetry transcripts",
        "confidence": 0.93
    },
    {
        "id": "OIE_007",
        "sentence": "Indian defense modernization initiatives prioritize automated content transformation across intelligence bureaus.",
        "subject": "Indian defense modernization initiatives",
        "relation": "prioritize",
        "object": "automated content transformation",
        "scope_modifier": "across intelligence bureaus",
        "confidence": 0.95
    }
]

df_oie = pd.DataFrame(openie_records)
csv_oie_path = os.path.join(OUT_DIR, "openie_fact_triplets.csv")
json_oie_path = os.path.join(OUT_DIR, "openie_fact_triplets.json")

df_oie.to_csv(csv_oie_path, index=False, encoding="utf-8")
with open(json_oie_path, "w", encoding="utf-8") as f:
    json.dump(openie_records, f, indent=2)

print(f"  [+] Open IE Fact Triplets: Saved {len(openie_records)} triplets to CSV & JSON")

print("\n[✔] Successfully generated all CSV and JSON benchmark datasets in:")
print(f"    {OUT_DIR}")
