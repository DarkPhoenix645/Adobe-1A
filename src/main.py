from heading_extractor import extract_headings_hybrid
import time
import json
import os

INPUT_DIR = "/app/input"
OUTPUT_DIR = "/app/output"

def process_all_pdfs():
    pdf_files = [f for f in os.listdir(INPUT_DIR) if f.lower().endswith(".pdf")]

    for pdf_file in pdf_files:
        input_path = os.path.join(INPUT_DIR, pdf_file)
        base_name = os.path.splitext(pdf_file)[0]
        output_path = os.path.join(OUTPUT_DIR, f"{base_name}.json")

        try:
            print(f"\n[+] Processing: {pdf_file}")
            start = time.perf_counter()

            result = extract_headings_hybrid(input_path)

            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(result, f, indent=2, ensure_ascii=False)

            end = time.perf_counter()
            elapsed = end - start
            print(f"[✓] Saved to: {output_path}  ⏱️ {elapsed:.2f} seconds")

        except Exception as e:
            print(f"[!] Failed to process {pdf_file}: {e}")

if __name__ == "__main__":
    process_all_pdfs()