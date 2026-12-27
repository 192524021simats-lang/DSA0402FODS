import numpy as np

student_scores = np.array([
    [85, 90, 78, 88],
    [92, 85, 80, 84],
    [78, 88, 85, 90],
    [89, 92, 82, 86]
])

subjects = ["Math", "Science", "English", "History"]
average = np.mean(student_scores, axis=0)
index = np.argmax(average)

print("Average score of each subject:")
for i in range(len(subjects)):
    print(subjects[i], ":", average[i])

print("Subject with highest average:", subjects[index])
print("Highest average score:", average[index])
