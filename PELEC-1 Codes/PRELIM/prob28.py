q1 = float(input("Quiz 1: "))
q2 = float(input("Quiz 2: "))
q3 = float(input("Quiz 3: "))

avg = (q1+q2+q3)/3

if avg >= 95: grade, remark = "A+", "Outstanding"
elif avg >= 90: grade, remark = "A", "Very Good"
elif avg >= 85: grade, remark = "B+", "Good"
elif avg >= 80: grade, remark = "B", "Very Satisfactory"
elif avg >= 75: grade, remark = "C", "Satisfactory"
else: grade, remark = "F", "Needs Improvement"

print("Average:", avg)
print("Grade:", grade)
print("Remarks:", remark)