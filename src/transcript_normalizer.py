import csv
from collections import OrderedDict

def normalize_transcript(csv_path: str) -> str:
   
    dialogue = []
    last_speaker = None
    buffer = []

    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        for row in reader:
            if len(row) < 4:
                continue

            speaker_raw = row[2].lower()
            text = row[3].strip()

            if not text:
                continue

            if "interviewer" in speaker_raw:
                speaker = "Interviewer"
            elif "candidate" in speaker_raw:
                speaker = "Candidate"
            else:
                speaker = "Other"

            if speaker == last_speaker:
                buffer.append(text)
            else:
                if buffer:
                    dialogue.append(f"{last_speaker}: {' '.join(buffer)}")
                buffer = [text]
                last_speaker = speaker

        if buffer:
            dialogue.append(f"{last_speaker}: {' '.join(buffer)}")

    return "\n".join(dialogue)
