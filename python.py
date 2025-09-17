# we will use pass in class to make class empty
# class Myclass:
#     pass

class Myclass:
    def __init__(self, name, age):
        self.name = name
        self.age =  age

    def __str__(self):
        return f"{self.name} {self.age}"
    
    def self_info(self):
        print(f"Name is {self.name} and age is {self.age}")
        
p1 = Myclass("Amit", 22)
p1.age = 23
print(p1)
del p1.age
p1.self_info()