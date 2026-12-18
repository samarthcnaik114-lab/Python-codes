import matplotlib.pyplot as plt

students = ['A', 'B', 'C', 'D', 'E']
marks = [85, 90, 75, 88, 95]

plt.bar(students, marks, label='Student Marks')

plt.title('Marks of Five Students')
plt.xlabel('Students')
plt.ylabel('Marks')
plt.legend()

plt.show()