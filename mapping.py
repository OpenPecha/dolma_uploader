import json

from text_uploader import write_json_file

def get_version_mapping():

    text_id = ["85eedd68-d56e-4086-bf0d-fd46cf9d0dfc", "f6d18089-518b-4720-b6dc-47c33e2df1df", "c64d4e76-94df-403b-aad5-48b79a530099"]

    with open("bo_dolma_id.json", "r", encoding="utf-8") as jsonfile:
        bo_dolma_id = json.load(jsonfile)
    with open("en_dolma_id.json", "r", encoding="utf-8") as jsonfile:
        en_dolma_id = json.load(jsonfile)
    with open("zh_dolma_id.json", "r", encoding="utf-8") as jsonfile:
        zh_dolma_id = json.load(jsonfile)

    text_mapping = {
        "text_mappings": []
    }

    final_list = []
    lst = []
    for i in bo_dolma_id["segments"]:
        lst.append(i["id"])
    final_list.append(lst)
    lst = []
    for i in en_dolma_id["segments"]:
        lst.append(i["id"])
    final_list.append(lst)
    lst = []
    for i in zh_dolma_id["segments"]:
        lst.append(i["id"])
    final_list.append(lst)
    
    for j in range(0, 3):
        for i in range(len(final_list[0])):
            if j == 0:
                text_mapping["text_mappings"].append({
                    "text_id": text_id[0],
                    "segment_id": final_list[0][i],
                    "mappings": [
                        {
                            "parent_text_id": text_id[1],
                            "segments": [
                                final_list[1][i]
                            ]
                        },
                        {
                            "parent_text_id": text_id[2],
                            "segments": [
                                final_list[2][i]
                            ]
                        }
                    ]
                })
            elif j == 1:
                text_mapping["text_mappings"].append({
                    "text_id": text_id[1],
                    "segment_id": final_list[1][i],
                    "mappings": [
                        {
                            "parent_text_id": text_id[0],
                            "segments": [
                                final_list[0][i]
                            ]
                        },
                        {
                            "parent_text_id": text_id[2],
                            "segments": [
                                final_list[2][i]
                            ]
                        }
                    ]
                })
            elif j == 2:
                text_mapping["text_mappings"].append({
                    "text_id": text_id[2],
                    "segment_id": final_list[2][i],
                    "mappings": [
                        {
                            "parent_text_id": text_id[0],
                            "segments": [
                                final_list[0][i]
                            ]
                        },
                        {
                            "parent_text_id": text_id[1],
                            "segments": [
                                final_list[1][i]
                            ]
                        }
                    ]
                })

    write_json_file("version_mapping.json", text_mapping)

def get_segment_id_list(file_name):
    with open(file_name, "r", encoding="utf-8") as jsonfile:
        data = json.load(jsonfile)
    lst = []
    for i in data["segments"]:
        lst.append({
            "segment_id": i["id"],
            "text_id": i["text_id"]
        })
    return lst

def get_commentary_mapping():

    look_up = []
    
    look_up.append(get_segment_id_list("bo_dolma_id.json"))
    look_up.append(get_segment_id_list("en_dolma_id.json"))
    look_up.append(get_segment_id_list("zh_dolma_id.json"))
    look_up.append(get_segment_id_list("bo_commentary_1_id.json"))
    look_up.append(get_segment_id_list("en_commentarry_1.json_id.json"))
    look_up.append(get_segment_id_list("zh_commentarry_1.json_id.json"))
    look_up.append(get_segment_id_list("bo_commentarry_2_id.json"))
    look_up.append(get_segment_id_list("en_commentarry_2.json_id.json"))
    look_up.append(get_segment_id_list("zh_commentarry_2.json_id.json"))

    commentary_mapping = {
        "mappings": []
    }

    for i in range(3, len(look_up)):
        for j in range(0, len(look_up[i])):
            commentary_mapping["mappings"].append({
                "text_id": look_up[i][j]["text_id"],
                "segment_id": look_up[i][j]["segment_id"],
                "mappings": [
                    {
                        "parent_text_id": look_up[0][j]["text_id"],
                        "segments": [
                            look_up[0][j]["segment_id"]
                        ]
                    },
                    {
                        "parent_text_id": look_up[1][j]["text_id"],
                        "segments": [
                            look_up[1][j]["segment_id"]
                        ]
                    },
                    {
                        "parent_text_id": look_up[2][j]["text_id"],
                        "segments": [
                            look_up[2][j]["segment_id"]
                        ]
                    }
                ]
            })
    
    write_json_file("commentary_mapping.json", commentary_mapping)


if __name__ == "__main__":

    get_commentary_mapping()
