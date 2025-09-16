

import csv

num_attributes = 6
a = []

print("\nThe given training dataset:\n")

# Make sure the filename is correct and the file is in the same directory
with open('ws.csv', 'r') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        a.append(row)
        print(row)

print("\nThe initial value of hypothesis:")
hypothesis = ['0'] * num_attributes
print(hypothesis)

# Find-S Algorithm
for i in range(len(a)):
    if a[i][-1].lower() == 'yes':  # only process positive examples
        for j in range(num_attributes):
            if hypothesis[j] == '0':
                hypothesis[j] = a[i][j]  
            elif hypothesis[j] != a[i][j]:
                hypothesis[j] = '?'  # generalize

print("\nFinal hypothesis:")
print(hypothesis)


