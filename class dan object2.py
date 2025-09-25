class animal: #parent class
 def __init__(self,name,age):
  self.name=name
  self.age=age
  class cat(animal): #child class
   def __init__(self, name,age, color, weight):
    super().__init__(name, age)
    self.color=color
    self.weight=weight

class dog(animal):#child class
 def __init__(self, name, age, types):
  super().__init__(name, age)
  self.types=types

