# Intrinsic Motivation Assessment Tool
# This script automates the scoring of a basic psychometric questionnaire.

print("--- Intrinsic Motivation Assessment ---")
print("Please answer the following questions on a scale of 1 to 5.")
print("(1 = Strongly Disagree, 5 = Strongly Agree)\n")

questions = [
    "1. I enjoy solving complex problems even if there is no external reward.",
    "2. Learning new skills is a primary driver for me.",
    "3. I feel satisfied when I master a difficult task."
]

total_score = 0

for q in questions:
    while True:
        try:
            answer = int(input(q + " [1-5]: "))
            if 1 <= answer <= 5:
                total_score += answer
                break
            else:
                print("Please enter a number between 1 and 5.")
        except ValueError:
            print("Invalid input. Please enter a number.")

print("\n--- Assessment Complete ---")
print(f"Total Intrinsic Motivation Score: {total_score} out of 15")

if total_score >= 12:
    print("Result: High Intrinsic Motivation. Ideal for autonomous and challenging roles.")
elif total_score >= 8:
    print("Result: Moderate Intrinsic Motivation.")
else:
    print("Result: Low Intrinsic Motivation. May require external incentives.")
