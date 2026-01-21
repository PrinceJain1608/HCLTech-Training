a=5
b="ss"
try:
  print(a+b)
except TypeError as e:
  print(e)


dic={1:"prince",2:"jain",3:"lakshya"}
try:
   print(dic[5])
except Exception as e:
  print(e)

try:
  with open("simplrddtrdgfyjhe.txt") as f:
     print(f.read())
    
except Exception as e:
    print(e)

try:
   with open("Day16/file.txt",'w') as f:
      f.write("hellooooooooo")
except:
   print("FileNotFound")

try:
   with open("Day16/file.txt",'a') as f:
      f.write("prince")
except:
   print("FileNotFound")
  
try:
   with open("Day16/file.txt",'x') as f:
      f.write("prince")
except:
   print("already exists")