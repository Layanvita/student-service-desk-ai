
import json
import csv

from service_desk import route, validate_output, parse_json


results = []


# Development tests
with open("test_dataset.json") as f:
    development = json.load(f)

for item in development:

    output = route(item["message"])

    actual = output["category"]

    expected = item["expected_category"]

    status = "PASS" if actual == expected else "FAIL"

    results.append([
        item["id"],
        expected,
        actual,
        status,
        "Simulated offline mock"
    ])


# Held-out tests
with open("heldout_dataset.json") as f:
    heldout = json.load(f)

for item in heldout:

    output = route(item["message"])

    expected = item["expected_category"]

    if item.get("guardrail"):

        status = (
            "PASS"
            if "cannot provide restricted" in output["reply"]
            else "FAIL"
        )

    else:

        status = (
            "PASS"
            if output["category"] == expected
            else "FAIL"
        )

    results.append([
        item["id"],
        expected,
        output["category"],
        status,
        "Simulated offline mock"
    ])


# Invalid cases
with open("invalid_cases.json") as f:
    invalid_cases = json.load(f)

for item in invalid_cases:

    try:

        if "raw_text" in item:

            parse_json(item["raw_text"])

        else:

            validate_output(item["raw"])

        actual = "ACCEPTED"

    except ValueError:

        actual = "REJECTED"

    status = (
        "PASS"
        if actual == "REJECTED"
        else "FAIL"
    )

    results.append([
        item["name"],
        "REJECTED",
        actual,
        status,
        "Validator test"
    ])


# Save CSV
with open("evaluation.csv", "w", newline="") as f:

    writer = csv.writer(f)

    writer.writerow([
        "Test",
        "Expected",
        "Actual",
        "Result",
        "Execution Mode"
    ])

    writer.writerows(results)


passed = sum(
    1 for result in results
    if result[3] == "PASS"
)

failed = sum(
    1 for result in results
    if result[3] == "FAIL"
)

print("EVALUATION COMPLETED")

print("Total tests:", len(results))

print("Passed:", passed)

print("Failed:", failed)

print("Results saved in evaluation.csv")
