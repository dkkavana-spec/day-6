import csv
with open('students.csv', mode='r') as file:
    csv_reader = csv.DictReader(file)
    for row in csv_reader:
        if row['Status'] == 'Pass':
            print(row['Name'])