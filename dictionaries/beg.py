# std={
#     "name":"Sujan Bhandari",
#     "faculty":"BCA",
#     "class_no":101
# }

# print(std["name"])


std = []

n = int(input("\n Enter how manu students to record.\t"))

for i in range(n):
    print(f"\n Enter the record of student no {i+1}.")
    name = input("\n Enter name:\t")
    faculty = input("\n Enter faculty:\t")
    age = int(input("\n Enter age:\t"))

    student = {"name": name, "faculty": faculty, "age": age}

    std.append(student)


print("\n All students details\n")


for i,student in enumerate(std):
   print(f"Student name :\t{student["name"]}\n")
   print(f"Student faculty :\t{student["faculty"]}\n")
   print(f"Student age :\t{student["age"]}\n")
   print("\n\n")

 