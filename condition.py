#AI = int(input("Enter marks of the first subject: "))
#ML = int(input("Enter marks of the second subject: "))
#DS = int(input("Enter marks of the third subject: "))
#JAVA = int(input("Enter marks of the fourth subject: "))
#total = AI+ML+DS+JAVA

chem = int(input("Enter the marks of chem: "))
phy = int(input("Enter the marks of phy: "))
math = int(input("Enter the marks of math: "))
total = math+chem+phy
percentage = total/3.0
print("Total =",total)
print("percentage =",percentage)
if phy >=40 and chem >=40 and math >=40:
    print("Pass")
else:
    print("Fail")


#add 3-4 line code for eligibility o f the candidate based on percentage and gender