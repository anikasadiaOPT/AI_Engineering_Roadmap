# save a dict {"name": "Rahim", "level": 3} to data.json, then load it back and print it.

import json

data = {"name": "Rahim", "level": 3}

with open("week01-python-revision/Day_03/data.json","w") as f:
    json.dump(data, f)

with open("week01-python-revision/Day_03/data.json","r") as f:
    loaded_data = json.load(f)
    print(loaded_data)