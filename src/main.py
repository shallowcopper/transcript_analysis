import json
from src.csv_reader import read_transcript_urls
from src.transcript_fetcher import fetch_transcript_json
from src.transcript_normalizer import normalize_transcript
from src.qa_extractor import extract_qa
from src.config import OUTPUT_PATH



def main():
    results = []

    urls = read_transcript_urls()
    
    for url in urls:
        print(f"Processing {url}")
        transcript_json = fetch_transcript_json(url)
        transcript_text = normalize_transcript(transcript_json)
        qa = extract_qa(transcript_text)

        results.append({
            "transcript_url": url,
            "questions": qa["questions"]
        })

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

        json.dump(results, f, indent=2)


if __name__ == "__main__":
    main()
    
