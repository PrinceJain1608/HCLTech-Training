try:
   with open("Day16/file.txt",'x') as f:
      f.write("prince")
except:
   print("already exists")