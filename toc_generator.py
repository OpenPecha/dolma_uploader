import json
import uuid
from text_uploader import write_json_file

def get_toc(file_name):
    with open(file_name, "r", encoding="utf-8") as jsonfile:
        data = json.load(jsonfile)

    toc = {
        "text_id": data["segments"][0]["text_id"],
        "sections": [
            {
                "id": str(uuid.uuid4()),
                "title": "01",
                "section_number": "01",
                "segments": []
            }
        ]
    }
    segment_number = 1
    for i in data["segments"]:
        toc["sections"][0]["segments"].append({
            "segment_id": i["id"],
            "segment_number": segment_number
        })
        segment_number += 1

    write_json_file(f"{file_name}_toc.json", toc)

if __name__ == "__main__":
    file_name = input("enter file name: ")
    get_toc(file_name)