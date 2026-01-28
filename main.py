import pandas as pd
import json
import csv
import os

csv_file = 'sample_data.csv'
json_file = 'data.json'

print("Checking if files exist...")
if os.path.exists(csv_file):
    print(f"CSV file '{csv_file}' exists.")
else:
    print(f"CSV file '{csv_file}' does not exist. Creating a sample CSV file...")
    with open(csv_file, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Math', 'Science', 'English'])
        writer.writerow(['Abi', 80, 90, 85])
        writer.writerow(['Sangavi', 70, 75, 80])
        writer.writerow(['Soundari', 85, 88, 92])
    print(f"Sample CSV '{csv_file}' created.")

if os.path.exists(json_file):
    print(f"JSON file '{json_file}' exists.")
else:
    print(f"JSON file '{json_file}' does not exist. Creating a sample JSON file...")
    sample_data = [
        {"Name": "Abi", "Math": 80, "Science": 90, "English": 85},
        {"Name": "Sangavi", "Math": 70, "Science": 75, "English": 80},
        {"Name": "Soundari", "Math": 85, "Science": 88, "English": 92}
    ]
    with open(json_file, 'w') as file:
        json.dump(sample_data, file, indent=4)
    print(f"Sample JSON '{json_file}' created.")

#Read CSV using pandas
print("\nReading CSV file using pandas...")
df = pd.read_csv(csv_file)
print(df)

# Process Data using pandas
print("\nProcessing data...")
# Calculate total and average for each student
df['Total'] = df[['Math', 'Science', 'English']].sum(axis=1)
df['Average'] = df[['Math', 'Science', 'English']].mean(axis=1)
print(df)

# Filter students with average > 80
top_students = df[df['Average'] > 80]
print("\nTop Students (Average > 80):")
print(top_students)

# Write processed data to new CSV

output_csv = 'processed_data.csv'
df.to_csv(output_csv, index=False)
print(f"\nProcessed data saved to '{output_csv}'")

# Read JSON file
print("\nReading JSON file...")
with open(json_file, 'r') as file:
    json_data = json.load(file)
print(json_data)

# Process JSON data

print("\nProcessing JSON data...")
for student in json_data:
    total = student['Math'] + student['Science'] + student['English']
    average = total / 3
    student['Total'] = total
    student['Average'] = average
print(json_data)

# Write processed data to new json
output_json = 'processed_data.json'
with open(output_json, 'w') as file:
    json.dump(json_data, file, indent=4)
print(f"\nProcessed JSON data saved to '{output_json}'")

# optional - CSV using csv module

print("\nReading CSV using csv module...")
with open(csv_file, mode='r') as file:
    reader = csv.reader(file)
    for row in reader:
        print(row)

print("\nWriting new CSV using csv module...")
with open('new_students.csv', mode='w', newline='') as file:
    writer = csv.writer(file)
    writer.writerow(['Name', 'Math', 'Science', 'English', 'Total', 'Average'])
    for index, row in df.iterrows():
        writer.writerow([row['Name'], row['Math'], row['Science'], row['English'], row['Total'], row['Average']])
print("New CSV file 'new_students.csv' created using csv module.")

# List all files in current directory

print("\nFiles in current directory:")
print(os.listdir('.'))