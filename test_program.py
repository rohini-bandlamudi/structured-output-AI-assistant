
import json

# Open the dataset file
with open("test_dataset.json", "r") as file:
    data = json.load(file)

# Display all test messages
for item in data:
    print("Student Message:", item["message"])
    print("Expected Category:", item["expected_category"])
    print("-----------------------------")
