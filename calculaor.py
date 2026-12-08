num1=int(input())
operator=input()
num2=int(input())
match operator:
    case'+':
        print(num1+num2)
    case'-':
        print(num1-num2)
    case'%':
        print(num1%num2)
    case'*':
        print(num1*num2)
    case'/':
        if(num2==0):
            print("number is not divisible by zero")
        else:
            print(num1/num2)
    case _:
        print("invalid operator")
        
