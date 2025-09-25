class Person:
 nama="Budi"

obj=Person()
print(type(obj))
print(obj.nama)

class p:
 def __init__(self, nama, age,score):
  self.nama=nama
  self.age=age
  self.score=score

p1=p("cecep",28,96)
p2=p("Budi", 30,90)

print(p1.__dict__)
print(p2.__dict__)

