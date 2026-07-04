class person:
    name="Bisakshi"
    networth = 10 
    occupation = "Software Developer"
    def info(self):
        print(f"{self.name} is a name {self.occupation}")

a = person()
a.name = "Shubham"
a.occupation = "Accountant"
a.info()
