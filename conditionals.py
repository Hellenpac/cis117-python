# Does a student qualifies for a scholarship?
# (gpa >= 3.5 AND units >= 30)
#              OR
# (gpa >= 3.8 AND honors_student)

gpa = float(input('What is your gpa? '))
units = float(input('How many units have you taken? '))
honors = input("Are you an honor student? (enter 'Y' or 'N')")

if (gpa >= 3.5 and units >=30) or (gpa >= 3.8 and honors == 'Y'):
    print("You qualify")
else:
    print("You do not qualify")
