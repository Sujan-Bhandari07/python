class Faculty:
   def __init__(self,fac):
      self.faculty=fac
      


class Student(Faculty):
   def __init__(self,name,age,roll_num,fac):
     super().__init__(fac)
     self.name=name
     self.age=age
     self.roll_num=roll_num
   def display(self):
      print("Name :",self.name)
      print("Age :",self.age)
      print("Roll_num :",self.roll_num)
      print("Faculty :",self.faculty)
  




sacar=Student("sacar",19,25,"bca")
sacar.display()

