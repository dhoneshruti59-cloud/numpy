import numpy as np
marks = np.random.randint(30, 101, size=(10, 5))

print("Student Marks (10 Students × 5 Subjects):")
print(marks)

total_marks = np.sum(marks, axis=1)
average_marks = np.mean(marks, axis=1)

print("\nTotal Marks of Each Student:")
print(total_marks)

print("\nAverage Marks of Each Student:")
print(average_marks)

highest_student = np.argmax(total_marks)
lowest_student = np.argmin(total_marks)

print("\nStudent with Highest Total Marks:")
print("Student", highest_student + 1)
print("Total Marks:", total_marks[highest_student])

print("\nStudent with Lowest Total Marks:")
print("Student", lowest_student + 1)
print("Total Marks:", total_marks[lowest_student])

class_mean = np.mean(marks)
class_std = np.std(marks)

print("\nOverall Class Mean:", class_mean)
print("Overall Class Standard Deviation:", class_std)

top3_indices = np.argsort(total_marks)[-3:][::-1]

print("\nTop 3 Students (Based on Total Marks):")
print("Student Numbers:", top3_indices + 1)

top3_marks = marks[top3_indices]

print("\nMarks of Top 3 Students:")
print(top3_marks)

reshaped_marks = marks.reshape(5, 10)

print("\nReshaped Array (5 × 10):")
print(reshaped_marks)