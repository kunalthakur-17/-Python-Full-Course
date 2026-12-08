# check a number is a prefect number or not:-

num = eval(input("Enter a number: "))
preTotal = 0
for i in range(1, num):
    if num % i==0:
        preTotal +=i

if preTotal == num:
    print("Its is a prefect Number")
else:
    print("Its is not a prefect Number")