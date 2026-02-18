students = {
    "Alice": 82,
    "Bob": 68,
    "Charlie": 90,
    "David": 74
}

print("Students scoring above 75:")
for name, marks in students.items():
    if marks > 75:
        print(name, ":", marks)
