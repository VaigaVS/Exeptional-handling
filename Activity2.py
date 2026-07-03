try:
    num1,num2=eval(input("Enter two numbers= "))

    result=num1/num2
    print(result)

except ZeroDivisionError:
    print("Division by 0 is error.")
except SyntaxError:
    print("Correct Input format:1,2")
except:
    print("wrong input")
else:
    print("No exceptions.")

finally:
    print("This will execut no matter what.")


    
