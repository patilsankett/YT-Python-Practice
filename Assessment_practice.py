a=int(input("Enter a number between 1 to 10 :"))
if a==0 or a>10:
    raise ValueError("1to10")

print(a)


try:
    num=int(input("Enter a Value"))
    div=50/num

except ZeroDivisionError:
    print("Num should not be Zero")

except ValueError:
    print("Int Value Only")

finally:
    print("Thanks")

class person: 
    def __init__(self,name):
        self.name=name

    def greet(self):
        print("Hello"+self.name)

obj1=person("Sanket")
obj2=person("Jay")   

