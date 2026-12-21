
import json
from main import classify_message

# Read held-out dataset
with open("heldout_dataset.json", "r") as file:
    test_data = json.load(file)

correct = 0
total = len(test_data)

print("\nHELD-OUT DATASET EVALUATION\n")

for item in test_data:

    message = item["message"]
    expected = item["expected_category"]

    actual = classify_message(message)

    if actual == expected:
        correct += 1
        result = "PASS"
    else:
        result = "FAIL"

    print("Message:", message)
    print("Expected:", expected)
    print("Actual:", actual)
    print("Result:", result)
    print("-" * 40)

accuracy = (correct / total) * 100 if total else 0

print("\nFINAL EVALUATION")
print("Total messages:", total)
print("Correct predictions:", correct)
print("Incorrect predictions:", total - correct)
print("Accuracy:", round(accuracy, 2), "%")
