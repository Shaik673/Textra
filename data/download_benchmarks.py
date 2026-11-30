"""
Textra NLP & Content Transformation Benchmark Downloader
=========================================================
This utility script downloads sample evaluation splits for:
1. Named Entity Recognition (CoNLL-2003 / OntoNotes format)
2. Universal Dependency Parsing (UD English-EWT)
3. Sentiment Analysis (Stanford Sentiment Treebank / SST-2)
4. Strategic Summarization & Transformation (BillSum / GovReport)

Usage:
    python download_benchmarks.py [--all] [--ner] [--ud] [--sentiment] [--summarization]
"""

import os
import sys
import json
import urllib.request
import argparse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
BENCHMARKS_DIR = os.path.join(BASE_DIR, "benchmarks")

SOURCES = {
    "ud_english_ewt": {
        "url": "https://raw.githubusercontent.com/UniversalDependencies/UD_English-EWT/master/en_ewt-ud-test.conllu",
        "filename": "en_ewt-ud-test.conllu",
        "description": "Universal Dependencies English EWT gold test set (Syntax & Dependencies)"
    },
    "sst2_sample": {
        "url": "https://raw.githubusercontent.com/clairett/pytorch-sentiment-classification/master/data/SST2/test.tsv",
        "filename": "sst2_test.tsv",
        "description": "Stanford Sentiment Treebank (SST-2) binary sentiment test set"
    },
    "conll2003_sample": {
        "url": "https://raw.githubusercontent.com/glample/tagger/master/dataset/eng.testb",
        "filename": "conll2003_test.txt",
        "description": "CoNLL-2003 gold standard Named Entity Recognition test set"
    }
}

def download_file(url: str, dest_path: str, desc: str):
    print(f"[*] Downloading {desc}...")
    print(f"    Source: {url}")
    try:
        req = urllib.request.Request(
            url,
            headers={"User-Agent": "Textra-NLP-Downloader/1.0"}
        )
        with urllib.request.urlopen(req, timeout=30) as response, open(dest_path, "wb") as out_file:
            out_file.write(response.read())
        size_kb = os.path.getsize(dest_path) / 1024
        print(f"    [+] Saved to: {dest_path} ({size_kb:.1f} KB)")
        return True
    except Exception as e:
        print(f"    [!] Error downloading {desc}: {e}")
        return False

def download_huggingface_summaries():
    print("[*] Fetching GovReport & BillSum sample summaries...")
    try:
        from datasets import load_dataset
        print("    Loading BillSum test split (5 samples)...")
        dataset = load_dataset("billsum", split="test[:5]")
        samples = []
        for i, item in enumerate(dataset):
            samples.append({
                "id": f"billsum_{i+1}",
                "title": item.get("title", ""),
                "text": item.get("text", "")[:3000], # First 3000 chars
                "gold_summary": item.get("summary", "")
            })
        out_path = os.path.join(BENCHMARKS_DIR, "billsum_samples.json")
        with open(out_path, "w", encoding="utf-8") as f:
            json.dump(samples, f, indent=2)
        print(f"    [+] Saved BillSum samples to: {out_path}")
    except ImportError:
        print("    [Notice] Hugging Face 'datasets' library is optional.")
        print("    To download Hugging Face benchmarks directly, run: pip install datasets")
        print("    Or access them directly at: https://huggingface.co/datasets/billsum")

def main():
    parser = argparse.ArgumentParser(description="Download benchmarks for Textra NLP Studio.")
    parser.add_argument("--all", action="store_true", help="Download all available benchmarks")
    parser.add_argument("--ud", action="store_true", help="Download Universal Dependencies EWT")
    parser.add_argument("--sentiment", action="store_true", help="Download Stanford Sentiment Treebank")
    parser.add_argument("--ner", action="store_true", help="Download CoNLL-2003 NER test set")
    parser.add_argument("--summaries", action="store_true", help="Download summarization samples")

    args = parser.parse_args()

    # Default to all if no specific flag provided
    if not any([args.all, args.ud, args.sentiment, args.ner, args.summaries]):
        args.all = True

    os.makedirs(BENCHMARKS_DIR, exist_ok=True)
    print("=" * 65)
    print("Textra NLP Studio - Benchmark & Evaluation Dataset Utility")
    print(f"Destination directory: {BENCHMARKS_DIR}")
    print("=" * 65)

    if args.all or args.ud:
        s = SOURCES["ud_english_ewt"]
        download_file(s["url"], os.path.join(BENCHMARKS_DIR, s["filename"]), s["description"])

    if args.all or args.sentiment:
        s = SOURCES["sst2_sample"]
        download_file(s["url"], os.path.join(BENCHMARKS_DIR, s["filename"]), s["description"])

    if args.all or args.ner:
        s = SOURCES["conll2003_sample"]
        download_file(s["url"], os.path.join(BENCHMARKS_DIR, s["filename"]), s["description"])

    if args.all or args.summaries:
        download_huggingface_summaries()

    print("\n[+] Benchmark setup complete! Files are available in:")
    print(f"    {BENCHMARKS_DIR}")

if __name__ == "__main__":
    main()
