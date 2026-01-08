import csv

def analyze_data(file_path):
    ages = []

    with open(file_path, newline="") as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            ages.append(int(row["age"]))

    average_age = sum(ages) / len(ages)
    print(f"Average age: {average_age:.2f}")

if __name__ == "__main__":
    analyze_data("data/sample_data.csv")
