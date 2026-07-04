# class student:
#     def __init__(self,name,subject,marks):
#         self.name = name
#         self.subject=subject
#         self.marks = marks
    
#     def display(self):
#         print("Name",self.name)
#         print("Subject:",self.subject)
#         print("Marks",self.marks)

#     def is_pass(self):
#         if self.marks >= 40:
#             print("Result: Pass")
#         else:
#             print("Result: Fail") 
# s1 = student("Bisakshi","python",98)
# s2 = student("Rahul","AI",99)

# s1.display()
# s2.is_pass()

class Car:
    def __init__(self,name,brand,model,price):
        self.name = name
        self.brand = brand
        self.model = model
        self.price = price

    def display(self):
        print("Name",self.name)
        print("Brand",self.brand)
        print("Model",self.model)
        print("Price",self.price)
        
    def is_expensive(self):
        if self.price>40000:
            print("Expensive car") 
        else:
            print("Affordable car")  
s1 = Car("Maruti","suzuki","BWRR1",10000)
s2 = Car("Toyota","suzuki","BWRR2",70000)            

s1.display()
s2.is_expensive()   
print("----------------")

s2.display()
s2.is_expensive()              