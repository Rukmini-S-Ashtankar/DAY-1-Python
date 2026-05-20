#The first parameters (5) is the size of the array next is an array of integers the totalof distance is 12 as per the calculation below.
#10-11=1
#11-7=4
#7-12=5
#12-14=2
#Total distance- 1+4+5+2=12

mylist =[]
N = int(input("Enter the value of N: ")) #5
for i in range(N):
    val = int(input("Enter the value:"))
    mylist.append(val)
print(mylist)