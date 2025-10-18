class student:
 def _init_(self,name,roll_no):
  self.name = name
  self.roll_no = roll_no
  print("Inside Constructor:")
  print("Name:",self.name)
  print("Roll Number:",self.roll_no)
 def update_marks(self,marks):
  self.marks=marks
  print('\nInside Instance Method:')
  print(f"{self.name}'sMarks Updated to:",self.marks)
  s1 = student("Anil",101)
  print("\nOut side of class:")
  print("Name(before):",s1.name)
  s1.name = "Anil Kumar"
  print("Name(after):",s1.name)
  s1.update_marks(85)
  print("Marks(outside):",s1.marks)