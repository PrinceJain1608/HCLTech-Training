import pandas as pd
s=pd.Series([1,2,3,4,5])
print(s)

import pandas as pd
s=pd.Series([1,2,3,4,5],index=['a','b','c','d','e'])
print(s)
print(s["a"])

import pandas
mydataset={
  "cars":["BMW","Volvo","Ford"],
  "passings":[3,7,2]
}
myvar=pandas.DataFrame(mydataset)   # 1D me series use krenge
print(myvar)                        # 2D me DataFrame use krenge
print(type(myvar))
print(id(myvar))
print(pandas.__version__)

import pandas as pd
a=[1,7,2]
myvar=pd.Series(a)
print(myvar)

import pandas as pd
calories={"day1":420,"day2":380,"day3":200}
myvar=pd.Series(calories)
print(myvar)

import pandas as pd
calories={"day1":420,"day2":380,"day3":200}
myvar=pd.Series(calories)
print(myvar.to_string())  # to hide type

import pandas as pd
calories={"day1":420,"day2":380,"day3":200}
myvar=pd.Series(calories,index=["day1","day2"])
print(myvar.to_string())

import pandas as pd
mydataset={
  "cars":["BMW","Volvo","Ford"],
  "passings":[3,7,2]
}
df=pd.DataFrame(mydataset)
print(df)

import pandas as pd
data = {
    "calories" : [420, 380, 390],
    "duration" : [50, 40, 45]
}

myvar = pd.DataFrame(data)
print(myvar.to_string(index=False))
print(myvar.loc[0])

import pandas as pd
data={
  "Name":["Prince","Lakshya","Shruti"],
  "Age":[21,20,22],
  "Branch":["CSE","IT","EEE"],
  "Marks":[85,78,99]
}
df=pd.DataFrame(data)
print(df)
print(df["Name"])  # select single column

import pandas as pd
data={
  "Name":["Prince","Lakshya","Shruti"],
  "Age":[21,20,22],
  "Branch":["CSE","IT","EEE"],
  "Marks":[85,78,99]
}
df=pd.DataFrame(data)
print(df)
print(df[["Name","Marks","Age"]])  # select multiple column

import pandas as pd
data={
  "Name":["Prince","Lakshya","Shruti"],
  "Age":[21,20,22],
  "Branch":["CSE","IT","EEE"],
  "Marks":[85,78,99]
}
df=pd.DataFrame(data)
print(df)
print(df.loc[:,["Name"]])

import pandas as pd
data={
  "Name":["Prince","Lakshya","Shruti"],
  "Age":[21,20,22],
  "Branch":["CSE","IT","EEE"],
  "Marks":[85,78,99]
}
df=pd.DataFrame(data)
print(df)
print(df.iloc[:,0:2])  # select coloumn index based

# loc vs iloc
# name wise vs index wise

import pandas as pd
data={
  "Name":["Prince","Lakshya","Shruti"],
  "Age":[21,20,22],
  "Branch":["CSE","IT","EEE"],
  "Marks":[85,78,99]
}
df=pd.DataFrame(data,index=["Day1","Day2","Day3"])
print(df)

import pandas as pd
df=pd.read_csv("data/data.csv")
print(df)
print(pd.options.display.max_rows)  # 60 default

import pandas as pd
df=pd.read_csv("data/data.csv")
print(df.head())  # if wants top 5 data

import pandas as pd
df=pd.read_csv("data/data.csv")
print(df.tail())  # if wants last 5 data

import pandas as pd
df=pd.read_csv("data/data.csv")
df.info()

import pandas as pd
df=pd.read_csv("data/data.csv")
print(df.describe())

import pandas as pd
pd.options.display.max_rows=99999 
df=pd.read_csv("data/iris.csv")
print(df)

import pandas as pd
#pd.options.display.max_rows=99999 
df=pd.read_csv("data/sampledata.csv")
print(df)

import pandas as pd
df=pd.read_csv("json/iris.json")
print(df.to_string)

import pandas as pd

data = {
  "Duration":{
    "0":60,
    "1":60,
    "2":60,
    "3":45,
    "4":45,
    "5":60
  },
  "Pulse":{
    "0":110,
    "1":117,
    "2":103,
    "3":109,
    "4":117,
    "5":102
  },
  "Maxpulse":{
    "0":130,
    "1":145,
    "2":135,
    "3":175,
    "4":148,
    "5":127
  },
  "Calories":{
    "0":409,
    "1":479,
    "2":340,
    "3":282,
    "4":406,
    "5":300
  }
}

df = pd.DataFrame(data)

print(df)

import pandas as pd
df=pd.read_csv("data/iris.csv")
print(df.head(10))

# returns a new dataframes with no empty cells
import pandas as pd
df=pd.read_csv("data/iris.csv")
new_df=pd.read_csv("data/iris.csv").dropna()
print(id(df))
print(id(new_df))
print(new_df)

# dropna() will return the new dataframe

import pandas as pd
df=pd.read_csv("data/iris.csv")
df.dropna(inplace=True)  # this removed the null value in the csv file
print(df)

import pandas as pd
df=pd.read_csv("data/iris.csv")
df.fillna({"sepal_length":5.1},inplace=True)  
print(df)

import pandas as pd
df=pd.read_csv("data/iris.csv")
x=df["petal_width"].mean()
df.fillna({"petal_width":x},inplace=True)
print(df.to_string())
df.to_csv("data/iris.csv",index=False)

import pandas as pd
df=pd.read_csv("data/portfolio_data.csv")
df["Date"]=pd.to_datetime(df["Date"],format="mixed")
print(df.to_string())

import pandas as pd
df=pd.read_csv("data/att.csv")
print(df.to_string())

import pandas as pd
df=pd.read_csv("data/att.csv")
df.loc[5,'DPZ']="542545"

import pandas as pd

df = pd.read_csv("data/portfolio_data.csv")

for x in df.index:
    if df.loc[x, "BTC"] > 8183.830078:
        df.drop(x, inplace=True)

print(df.to_string())
print(df.duplicated())
print(df.drop_duplicates(inplace=True))

import pandas as pd
df = pd.read_csv("data/datacorr.csv")
print(df.corr())


import pandas as pd

df = pd.read_csv("data/att.csv")


df = df.dropna(subset=["Participant Name"])

df["Joined at(beta)"] = pd.to_datetime(
    df["Joined at(beta)"], format="%I:%M:%S %p"
)

class_start_time = pd.to_datetime("1:00:00 pm", format="%I:%M:%S %p").time()

df["Late"] = df["Joined at(beta)"].dt.time > class_start_time
late_count = df.groupby("Participant Name")["Late"].sum()

most_late_student = late_count.idxmax()
most_late_count = late_count.max()

print("\n--- Late Count Per Student ---")
print(late_count)

print("\n--- Student Who Comes Late Most ---")
print("Name:", most_late_student)
print("Late Count:", most_late_count)
