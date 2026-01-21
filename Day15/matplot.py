import matplotlib
print(matplotlib.__version__)

# draw a line in a diagram  from position (0,6) to position (6,250)
import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6])
yval=np.array([6,250])
plt.plot(xval,yval)
plt.show()

# draw a line in a diagram  from position (0,6) to position (6,250)
import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6])
yval=np.array([6,250])
plt.plot(xval,yval,'p')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,6,5,3,7,9,1,5,-10])
plt.plot(xval,marker='o')   # o,*,X, D, p, |
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,6,5,3,7,9,1,5,-10])
plt.plot(xval,marker='o',ms=20)  
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,'o:r')
plt.plot(yval,'o:b')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mec='b')
plt.plot(yval,marker='o',ms=20,mec='g')  # edge color
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='r')
plt.plot(yval,marker='o',ms=20,mfc='g')
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='#4CAF50')
plt.plot(yval,marker='o',ms=20,mfc="#AF4C91")  # face color
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='#4CAF50',linestyle="dotted")
plt.plot(yval,marker='o',ms=20,mfc="#AF4C91",linestyle="solid")   # ls='-. , - , . , or
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='#4CAF50',linestyle="dotted")
plt.plot(yval,marker='o',ms=20,mfc="#AF4C91",ls=""or"")   # or==NONE
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='#4CAF50',linestyle="dotted")
plt.plot(yval,marker='o',ms=20,color="r")  
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='#4CAF50',linestyle="dotted")
plt.plot(yval,marker='o',ms=20,color="r",linewidth=20)  
plt.show()

import matplotlib.pyplot as plt
import numpy as np
x1=np.array([0,6,33,34,56,90])
y1=np.array([6,12,2,122,33,250])
x2=np.array([1,2,3,4,5,6])
y2=np.array([9,8,7,6,5,4])
plt.plot(x1,y1,x2,y2)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
plt.plot(xval,marker='o',ms=20,mfc='#4CAF50',linestyle="dotted")
plt.plot(yval,marker='o',ms=20,color="r",linewidth=20)  
plt.title("MY-GRAPH")
plt.xlabel("X-AXIS")
plt.ylabel("Y-AXIS")
plt.legend()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
font1={"family":"sherif","color":"blue","size":20}
plt.title("MY-GRAPH",fontdict=font1)
plt.xlabel("X-AXIS",fontdict=font1)
plt.ylabel("Y-AXIS",fontdict=font1)
plt.legend()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval=np.array([0,6,33,34,56,90])
yval=np.array([6,12,2,122,33,250])
font1={"family":"sherif","color":"blue","size":20}
plt.title("MY-GRAPH",fontdict=font1,loc="left")
plt.xlabel("X-AXIS",fontdict=font1)
plt.ylabel("Y-AXIS",fontdict=font1)
plt.legend()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval = np.array([0, 6, 33, 34, 56, 90])
yval = np.array([6, 12, 2, 122, 33, 250])
font1 = {
    "family": "serif",
    "color": "blue",
    "size": 20
}
plt.plot(xval, yval, marker='o', label="Sample Data")
plt.title("MY-GRAPH", fontdict=font1, loc="left")
plt.xlabel("X-AXIS", fontdict=font1)
plt.ylabel("Y-AXIS", fontdict=font1)
plt.legend()
plt.grid()
plt.show()

import matplotlib.pyplot as plt
import numpy as np
xval = np.array([0, 6, 33, 34, 56, 90])
yval = np.array([6, 12, 2, 122, 33, 250])
font1 = {
    "family": "serif",
    "color": "blue",
    "size": 20
}
plt.plot(xval, yval, marker='o', label="Sample Data")
plt.title("MY-GRAPH", fontdict=font1, loc="left")
plt.xlabel("X-AXIS", fontdict=font1)
plt.ylabel("Y-AXIS", fontdict=font1)
plt.legend()
plt.grid(color="green",linestyle="-.",linewidth=5)
plt.show()


#Matplotlib Subplot 
import matplotlib.pyplot as plt
import numpy as np

#plot 1:
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(1, 2, 1) #the figure has 1 row, 2 columns, and this plot is the first plot.
plt.plot(x,y)

#plot 2:
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40]) 

plt.subplot(1, 2, 2) #the figure has 1 row, 2 columns, and this plot is the second plot.
plt.plot(x,y)

plt.show()


#Draw 6 plots: 
import matplotlib.pyplot as plt
import numpy as np

x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 3, 1)
plt.plot(x,y)

x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 3, 2)
plt.plot(x,y)

x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 3, 3)
plt.plot(x,y)

x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 3, 4)
plt.plot(x,y)

x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(2, 3, 5)
plt.plot(x,y)

x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(2, 3, 6)
plt.plot(x,y)

plt.show()

## title() function 
import matplotlib.pyplot as plt
import numpy as np

#plot 1:
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(1, 2, 1)
plt.plot(x,y)
plt.title("SALES")

#plot 2:
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(1, 2, 2)
plt.plot(x,y)
plt.title("INCOME")

plt.show()

######         Super Title   
import matplotlib.pyplot as plt
import numpy as np

#plot 1:
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(1, 2, 1)
plt.plot(x,y)
plt.title("SALES")

#plot 2:
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(1, 2, 2)
plt.plot(x,y)
plt.title("INCOME")

plt.suptitle("MY SHOP")
plt.show()

######         SCATTER
import matplotlib.pyplot as plt
import numpy as np

#plot 1:
x = np.array([0, 1, 2, 3])
y = np.array([3, 8, 1, 10])

plt.subplot(1, 2, 1)
plt.scatter(x,y)
plt.title("SALES")

#plot 2:
x = np.array([0, 1, 2, 3])
y = np.array([10, 20, 30, 40])

plt.subplot(1, 2, 2)
plt.scatter(x,y)
plt.title("INCOME")

plt.suptitle("MY SHOP")
plt.show()

#Matplotlib Scatter 
import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])

plt.scatter(x, y)
plt.show()

### Draw two plots on the same figure 
import matplotlib.pyplot as plt
import numpy as np

#day one, the age and speed of 13 cars:
x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
plt.scatter(x, y)

#day two, the age and speed of 15 cars:
x = np.array([2,2,8,1,15,8,12,9,7,3,11,4,7,14,12])
y = np.array([100,105,84,105,90,99,90,95,94,100,79,112,91,80,85])
plt.scatter(x, y)

plt.show()

#Include the actual colormap 
import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
colors = np.array([0, 10, 20, 30, 40, 45, 50, 55, 60, 70, 80, 90, 100])

plt.scatter(x, y, c=colors, cmap='viridis')
plt.colorbar()
plt.show()

#Alpha: You can adjust the transparency of the dots with the alpha argument

import matplotlib.pyplot as plt
import numpy as np

x = np.array([5,7,8,7,2,17,2,9,4,11,12,9,6])
y = np.array([99,86,87,88,111,86,103,87,94,78,77,85,86])
sizes = np.array([20,50,100,200,500,1000,60,90,10,300,600,800,75])

plt.scatter(x, y, s=sizes, alpha=0.5)

plt.show()

#Combine Color Size and Alpha 
#Create random arrays with 100 values for x-points, y-points, colors and sizes: 

import matplotlib.pyplot as plt
import numpy as np

x = np.random.randint(100, size=(100))
'''
Generates 100 random integers
Each value is between 0 and 99
Used for the X-axis
Together, (x[i], y[i]) makes one point
'''
y = np.random.randint(100, size=(100))
colors = np.random.randint(100, size=(100))
'''
One color value per point
Values are mapped to colors using a colormap
Represents a third dimension
'''
sizes = 10 * np.random.randint(100, size=(100))
'''
np.random.randint(100, size=(100)) → values 0–99
Multiply by 10 → sizes become 0–990
Controls marker area
'''
plt.scatter(x, y, c=colors, s=sizes, alpha=0.5, cmap='nipy_spectral') #Color scheme (rainbow-like)
plt.colorbar()
plt.show()

# BAR
import matplotlib.pyplot as plt
import numpy as np
X=np.array(["A","B","C"])
Y=np.array([6,4,9])
plt.bar(X,Y)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
X=np.array(["A","B","C"])
Y=np.array([6,4,9])
plt.barh(X,Y)  # horizontal
plt.show()

import matplotlib.pyplot as plt
import numpy as np
X=np.array(["A","B","C"])
Y=np.array([6,4,9])
plt.bar(X,Y,color="red",width=0.3)
plt.show()

import matplotlib.pyplot as plt
import numpy as np
X=np.array(["A","B","C"])
Y=np.array([6,4,9])
plt.bar(X,Y,height=0.2)
plt.show()

import matplotlib.pyplot as plt
import numpy as np

Y = np.array([6, 4, 9])

plt.hist(Y)
plt.show()


#A simple pie chart:
import matplotlib.pyplot as plt
import numpy as np

y = np.array([35, 25, 25, 15])

plt.pie(y)
plt.show()

#Labels
# Add labels to the pie chart with the labels parameter.The labels parameter must be an array with one label for each wedge:

import matplotlib.pyplot as plt
import numpy as np

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]

plt.pie(y, labels = mylabels)
plt.show()

#Using Explode
import matplotlib.pyplot as plt
import numpy as np

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
myexplode = [0.2, 0, 0, 0] #Distance of each slice from center
'''
Moves slices away from the center
0.2 → the first slice (Apples) is pushed outward
0 → remaining slices stay normal
'''
plt.pie(y, labels = mylabels, explode = myexplode,shadow=True)
plt.show()

