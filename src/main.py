from heading_extractor import extract_headings_hybrid
import time
import json
import os

input_dir_to_use = "app/input"
output_dir_to_use = "app/output"

def process_all_pdfs():
    """
    Processes all PDF files found in the determined input directory
    and saves the output to the determined output directory.
    """

    # Ensure the output directory exists
    os.makedirs(output_dir_to_use, exist_ok=True)

    pdf_files = [
        f for f in os.listdir(input_dir_to_use) if f.lower().endswith(".pdf")
    ]

    if not pdf_files:
        print(f"No PDF files found in {input_dir_to_use}. Exiting.")
        return

    for pdf_file in pdf_files:
        input_path = os.path.join(input_dir_to_use, pdf_file)
        base_name = os.path.splitext(pdf_file)[0]
        output_path = os.path.join(output_dir_to_use, f"{base_name}.json")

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