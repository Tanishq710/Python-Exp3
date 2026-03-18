n(input("Enter number whose factorial you want to calculate:"))
n<0
print("Factorial doesnt exist for negative number")
n==0
print("The Factorial for 0 is 1")

f=1
for i in range(1,n+1):
    f=f*i

t("The factorial of number is ",f)

