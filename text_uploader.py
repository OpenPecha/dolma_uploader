import csv
import json

def read_dolma_csv(file_path='dolma.csv'):
    data = []
    with open(file_path, mode='r', newline='', encoding='utf-8') as csvfile:
        reader = csv.reader(csvfile)
        headers = next(reader, None)
        for row in reader:
            data.append(row)
    return headers, data

def write_json_file(file_name, data):
    with open(file_name, 'w', encoding='utf-8') as jsonfile:
        json.dump(data, jsonfile, ensure_ascii=False, indent=4)

if __name__ == "__main__":
    headers, data = read_dolma_csv()
    print(headers)

    # json_data = {
    #     "text_id": "b2a5f75c-6c61-4c7a-a9b9-f311dab33c39",
    #     "segments": []
    # }
    # for row in data:
    #     json_data["segments"].append({
    #         "content": row[8],
    #         "type": "source",
    #         "mapping": []
    #     })

    # write_json_file("zh_commentarry_2.json", json_data)