def Armstrong_number(num1):
    updated = num1
    length = len(str(num1))
    sum = 0
    while(num1!=0):
        rem = num1%10
        sum=sum+rem**length
        num1//=10
    if updated == sum:
        return 'Armstrong Number'
    else:
        return 'Not a Armstrong Number'
    

print(Armstrong_number(1))
print(Armstrong_number(32))
print(Armstrong_number(153))
print(Armstrong_number(9474))
print(Armstrong_number(1646))