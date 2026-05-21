# Student Score Average Calculator with Exception Handling

print("Student Score Average Calculator")

try:
    student_name = input("Enter student's name: ")

    number_of_subjects = int(input("How many subjects do you have? "))

    if number_of_subjects <= 0:
        raise ValueError("Number of subjects must be greater than zero.")

    total_score = 0

    for i in range(number_of_subjects):
        score = float(input(f"Enter score for subject {i + 1}: "))

        if score < 0 or score > 100:
            raise ValueError("Scores must be between 0 and 100.")

        total_score += score

    average = total_score / number_of_subjects

    print("\n----- RESULT -----")
    print("Student Name:", student_name)
    print("Total Score:", total_score)
    print("Average Score:", round(average, 2))

    if average >= 70:
        print("Grade: A")
    elif average >= 60:
        print("Grade: B")
    elif average >= 50:
        print("Grade: C")
    elif average >= 40:
        print("Grade: D")
    else:
        print("Grade: F")

except ValueError as ve:
    print("Input Error:", ve)

except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")

except Exception as e:
    print("An unexpected error occurred:", e)

finally:
    print("\nProgram execution completed.")