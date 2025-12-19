from re import A
import matplotlib.pyplot
from numpy import average
import pandas as pd
import matplotlib.pyplot as plt
s = pd.read_json("students.json")
c = pd.read_json("classes.json")
l = pd.read_json("lesson.json")
student = pd.DataFrame(s)
classes = pd.DataFrame(c)
lesson = pd.DataFrame(l)

#df = pd.DataFrame()
group = student.groupby("class_id")["name"].count() #name of students by classess

merg = pd.merge(student,classes,    left_on="class_id",
    right_on="id",
    how="left")
mergw = merg[merg["average_mark"] > 80].groupby("class_id").max("average_mark")["average_mark"]#all students that learn in classes where avmark more than 80

terms = lesson.groupby("term").agg(max=("credits", "max"))#lesson with max credits on each term

first3 = classes.sort_values("average_mark",ascending = 0).head(3)[["name","average_mark"]]#top 3 classes by avmark
first3c = merg.groupby("name_y").head(1)[["name_y","name_x"]]#3 students from each class
termsum = lesson.groupby("term")["credits"].sum()#sum of credits by term
print(group)
print(mergw)
print(terms)
print(first3)
print(first3c)
print(termsum)
first3.plot(kind = "bar",x = 'name',y = 'average_mark')
plt.ylabel("a")
plt.show()