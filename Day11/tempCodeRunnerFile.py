import random
class train:
   def __init__(self):
      print("WELCOME TO INDIAN RAILWAYS")
   def book(self,n):
      self.n=n
      print("The Train number is ",self.n)
   def status(self,n):
      self.n=n
      print("Total seats you want to book is/are ",self.n)
   def fare(self,n):
      self.n=n
      print("Your total fare is ",self.n)
t=train()
t.book(12196)
t.status(3)
t.fare(random.randint(500,600))


   