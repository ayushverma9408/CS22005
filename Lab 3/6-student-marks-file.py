'''
Question 6: Read student marks from a text file, calculate total,
average and grade, and append the results to an output file.
'''

with open("students.txt", "r") as f1, open("results.txt", "a") as f2:
    for line in f1:
        fields = line.strip().split(",")

        if len(fields) != 5:
            print("Skipping invalid record:", line.strip())
            continue

        roll, name = fields[0], fields[1]
        m1, m2, m3 = map(int, fields[2:])

        total = m1 + m2 + m3
        average = total / 3

        if average >= 90:
            grade = "A+"
        elif average >= 80:
            grade = "A"
        elif average >= 70:
            grade = "B"
        elif average >= 60:
            grade = "C"
        elif average >= 50:
            grade = "D"
        else:
            grade = "F"

        result = (
            f"Roll No: {roll}, Name: {name}, "
            f"Total: {total}, Average: {average:.2f}, Grade: {grade}"
        )

        f2.write(result + "\n")
        print(result)

print("Results written successfully.")
