
#“uncomment one block at a time to run it”
#1.
# dict1={
#     "table":"a piece of furniture" +" " "or"" " "list of facts & figures",
#     "cat":"a small animal"
# }
# print(dict1)

# print("or")
# dict1={
#     "table":["a piece of furniture","list of facts & figures"],
#     "cat":"a small animal"
# }
# print(dict1)

#2.
# subjects={
#     "python","java","c++","python","javascript","java","python","java","c++","c"}
# print(len(subjects))

#3.
# students_marks_list={}
# list1=list()
# list2=list()
# n=int(input("enter number of subjects:"))
# for i in range(n):
#     subject=input("enter the subject")
#     marks=int(input("enter the marks of that subject"))
#     list1.append(subject)
#     list2.append(marks)

# for i in range(len(list1)):
#     students_marks_list.update({list1[i]:list2[i]})
# print(students_marks_list)

#claude's code
# students_marks = {}
# n = int(input("Enter number of subjects: "))
# for _ in range(n):
#     subject = input("Enter the subject: ")
#     marks = int(input("Enter the marks of that subject: "))
#     students_marks[subject] = marks
# print(students_marks)
 
  
