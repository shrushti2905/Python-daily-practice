import matplotlib.pyplot as plt

subjects = ["Python", "Java", "DBMS", "DSA"]
marks = [85, 75, 90, 80]

plt.bar(subjects, marks, color="skyblue")

plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.title("Subject Wise Marks")
plt.show()