student1="Azam Z"
student2="Basha Bhargav"
student3="Suraj Kumar"
student4="Sagar Singh"
student4="Akash H"
student5="Dhanush"
student6="Punith"
student7="Dhananjay"
student8="Karthik"
student9="chandru"
student10="yashwanth"

student_name=["Azam Z","Basha Bhargav","Suraj Kumar","Sagar Singh","Akash H",
              "Dhanush","Punith","Dhananjay","Karthik","chandru","yashwanth"];
print(student_name)
print("--------------")
print(student_name[1])

print("--------------")
print(student_name[6])

print("--------------")
student_name[1]="Babu"
print(student_name)

print(student_name[1])
student_name.append("tony")
print(f"added tony:{student_name}")

student_name.remove("Sagar Singh")
print(f"Remove Sagar:{student_name}")

student_name.remove("chandru")
print(f"Remove chandru:{student_name}")

student_name.insert(3,"Jimmy")
print(student_name)

student_name.insert(7,"sandy")
print(student_name)

student_name.insert(5,"Bhai")
print(student_name)

student_name.pop(3)
student_name.pop(8)
student_name.pop(9)
print(student_name)

print(f"Length of list is:{len(student_name)}")
print(student_name.reverse())




















