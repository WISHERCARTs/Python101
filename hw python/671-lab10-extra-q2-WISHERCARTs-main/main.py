num = int(input())
student_dict = {}

for i in range(num):
    fname = input()
    lname = input()
    score = float(input())
    student_dict[(fname,lname)] = score

max_value = max(student_dict.values())
for k,v in student_dict.items():
    if max_value == v:
        print('Firstname:', k[0] + ',  Last name:',k[1])