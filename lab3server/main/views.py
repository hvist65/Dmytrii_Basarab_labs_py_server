#from django.http import response
from django.shortcuts import render
#from pandas._libs.tslibs.timedeltas import Components
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializer import *
# Create your views here.
from .repositories import UnitOfWork
from main import serializer
import pandas as pd
import plotly.express as px
from .forms import Termform,Minmarkform
from bokeh.plotting import figure, show
from bokeh.embed import components
from bokeh.resources import CDN

uow = UnitOfWork()

@api_view(['GET'])
def get_Report(request):
    res = [
        uow.student.get_count(),
        uow.klass.get_count(),
        uow.teacher.get_count(),
        uow.lesson.get_count(),
        uow.lessontime.get_count(),
        uow.room.get_count(),
        uow.shedule.get_count()
    ]
    return Response(res)



@api_view(['GET','POST'])
def get_insert_Student(request):
    if request.method == 'GET':
        return Response(StudentSerializer(uow.student.get_all(),many = True).data)
    else:
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            name = data.get("name")
            surname = data.get("surname")
            class_id = data.get("class_id")#students.class_id expects object not int
            phone = data.get("phone")
            email = data.get("email")
            res = uow.student.add(name, surname, class_id, phone, email)
            return Response(True,status = 201)
        else:
            return Response(serializer.errors,status = 400)



@api_view(['GET','DELETE','PUT'])
def get_delete_update_Student_by_id(request,id):
    if request.method == 'GET':
        return Response(StudentSerializer(uow.student.get_by_id(id)).data)
    elif request.method == 'DELETE':
        return Response(uow.student.delete_by_id(id))
    else:
        serializer = StudentSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            result = uow.student.update_by_id(id,data)
            return Response(result,status = 200)
        else:
            return Response(serializer.errors,status = 400)




#@api_view(['DELETE'])
#def delete_Student(request,id):
#    return Response(uow.student.delete_by_id(id))











@api_view(['GET'])
def get_Class(request):
    return Response(ClassSerializer(uow.klass.get_all(),many = True).data)
@api_view(['GET'])
def get_Class_by_id(request,id):
    return Response(ClassSerializer(uow.klass.get_by_id(id)).data)

@api_view(['POST'])#insert
def insert_Class(request):
    serializer = ClassSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        name = data.get("name")
        number_of_students=data.get("number_of_students")
        average_mark = data.get("average_mark)")
        res = uow.klass.add(name,number_of_students,average_mark)
        return Response(True,status = 201)
    else:
        return Response(serializer.errors,status = 400)

@api_view(['PUT'])#update
def update_Class(request,id):
    serializer = ClassSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data

        result = uow.klass.update_by_id(id,data)
        return Response(result,status = 200)
    else:
        return Response(serializer.errors,status = 400)
@api_view(['DELETE'])
def delete_Class(request,id):
    return Response(uow.klass.delete_by_id(id))









@api_view(['GET'])
def get_Lesson(request):
    return Response(LessonSerializer(uow.lesson.get_all(), many=True).data)

@api_view(['GET'])
def get_Lesson_by_id(request, id):
    return Response(LessonSerializer(uow.lesson.get_by_id(id)).data)

@api_view(['POST'])
def insert_Lesson(request):
    serializer = LessonSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.lesson.add(**data
            #data.get("name"),
            #data.get("credits"),
            #data.get("term")
        )
        return Response(res, status=201)
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
def update_Lesson(request, id):
    serializer = LessonSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.lesson.update_by_id(id, data)
        return Response(res, status=200)
    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_Lesson(request, id):
    return Response(uow.lesson.delete_by_id(id))






@api_view(['GET'])
def get_Lesson_time(request):
    return Response(LessonTimeSerializer(uow.lesson_time.get_all(), many=True).data)

@api_view(['GET'])
def get_Lesson_time_by_id(request, id):
    return Response(LessonTimeSerializer(uow.lesson_time.get_by_id(id)).data)

@api_view(['POST'])
def insert_Lesson_time(request):
    serializer = LessonTimeSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.lesson_time.add(
            data.get("start_time"),
            data.get("end_time")
        )
        return Response(res, status=201)
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
def update_Lesson_time(request, id):
    serializer = LessonTimeSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.lesson_time.update_by_id(id, data)
        return Response(res, status=200)
    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_Lesson_time(request, id):
    return Response(uow.lesson_time.delete_by_id(id))





@api_view(['GET'])
def get_Room(request):
    return Response(RoomSerializer(uow.room.get_all(), many=True).data)

@api_view(['GET'])
def get_Room_by_id(request, id):
    return Response(RoomSerializer(uow.room.get_by_id(id)).data)

@api_view(['POST'])
def insert_Room(request):
    serializer = RoomSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.room.add(
            data.get("number_of_room"),
            data.get("floor")
        )
        return Response(res, status=201)
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
def update_Room(request, id):
    serializer = RoomSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.room.update_by_id(id, data)
        return Response(res, status=200)
    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_Room(request, id):
    return Response(uow.room.delete_by_id(id))





@api_view(['GET'])
def get_Teacher(request):
    return Response(TeacherSerializer(uow.teacher.get_all(), many=True).data)

@api_view(['GET'])
def get_Teacher_by_id(request, id):
    return Response(TeacherSerializer(uow.teacher.get_by_id(id)).data)

@api_view(['POST'])
def insert_Teacher(request):
    serializer = TeacherSerializer(data=request.data)
    if serializer.is_valid():
        datan = serializer.validated_data
        res = uow.teacher.add(**datan)
        return Response(res, status=201)
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
def update_Teacher(request, id):
    serializer = TeacherSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.teacher.update_by_id(id, data)
        return Response(res, status=200)
    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_Teacher(request, id):
    return Response(uow.teacher.delete_by_id(id))





@api_view(['GET'])
def get_Shedule(request):
    return Response(SheduleSerializer(uow.shedule.get_all(), many=True).data)

@api_view(['GET'])
def get_Shedule_by_id(request, id):
    return Response(SheduleSerializer(uow.shedule.get_by_id(id)).data)

@api_view(['POST'])
def insert_Shedule(request):
    serializer = SheduleSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.shedule.add(
            data.get("day"),
            data.get("lesson_id"),
            data.get("class_id"),
            data.get("teacher_id"),
            data.get("room_id"),
            data.get("time_id"),
        )
        return Response(res, status=201)
    return Response(serializer.errors, status=400)

@api_view(['PUT'])
def update_Shedule(request, id):
    serializer = SheduleSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data
        res = uow.shedule.update_by_id(id, data)
        return Response(res, status=200)
    return Response(serializer.errors, status=400)

@api_view(['DELETE'])
def delete_Shedule(request, id):
    return Response(uow.shedule.delete_by_id(id))



def first_q(request):
    student = Student.objects.all().values()
    clas = Class.objects.all().values()

    df = pd.DataFrame(student)
    dfc = pd.DataFrame(clas)
    merged = pd.merge(
        df,
        dfc,
        left_on="class_id_id",
        right_on="id",
        how="right")
    
    #group = df.groupby("class_id_id")[["name","surname"]].apply(lambda x: x.to_dict(orient="records"))
    group = merged.groupby("name_y")["name_x"].count().reset_index(name="students_count")
    fig = px.pie(group,
             names="name_y",
             values="students_count",
             title="Student count in each class")
    

    chart = fig.to_html()
    return render(request,"main/first.html",{"chart":chart})


def second_q(request):
    classes = Class.objects.all().values()

    form = Minmarkform()
    minmark = request.GET.get('minmark')

    if minmark:
        classes = classes.filter(average_mark__gte = int(minmark))

    c = pd.DataFrame(classes)
    fig = px.bar(c,x = "number_of_students", y = "average_mark")

    chart = fig.to_html()
    return render(request,"main/second.html",{"chart":chart,"form":form})

#@api_view(['GET'])#using agg funcs on lesson
def third_q(request):
    form = Termform()
    start = request.GET.get('start')
    end = request.GET.get('end')


    lesson = Lesson.objects.all()

    if start:
        lesson = lesson.filter(term__gte=int(start))
    if end:
        lesson = lesson.filter(term__lte=int(end))

    lesson = lesson.values()

    l = pd.DataFrame(lesson)
    if l.empty:
        fig = px.bar(x=[0], y=[0], title="No data")
        terms = []
    else:
        terms = l.groupby("term").agg(
            max=("credits", "max"),mean = ("credits", "mean"),min = ("credits", "min")
        ).reset_index()

        fig = px.bar(
            terms,
            x="term",
            y="max",
            title="Max credits of each term",
            color_discrete_sequence=['blue'],
            
        )
        




        terms = terms.to_dict(orient="records")

    chart1 = fig.to_html()
    #return Response(terms)
    return render(request,"main/third.html",{"data": terms,"chart":chart1,"form":form})

def fourth_sixth_q(request):
    classes = Class.objects.all().values()
    student = Student.objects.all().values()
    lesson = Lesson.objects.all().values()



    s = pd.DataFrame(student)
    c = pd.DataFrame(classes)
    
    first3 = c.sort_values("average_mark",ascending = 0).head(3)[["name","average_mark"]]#top 3 classes by avmark


    merg = pd.merge(s,c,    left_on="class_id_id",
    right_on="id",
    how="right")
    merg = merg.groupby("name_y").head(3)[["name_y","name_x"]]


    form = Minmarkform()
    minmark = request.GET.get('minmark')

    if minmark:
        lesson = lesson.filter(term__gte = int(minmark))



    l = pd.DataFrame(lesson)
    if l.empty:
        fig3 = px.bar(x=[0], y=[0], title="No data")
        six = []
    else:
        six = l.groupby("term")[["credits"]].sum().reset_index()
        fig3 = px.line(six,x = 'term',y = 'credits').to_html()




    fig1 = px.bar(first3,x = 'name',y = 'average_mark').to_html()
    fig2 = px.scatter(merg,x = 'name_y',y = 'name_x').to_html()
    
    charts = [fig1,fig2,fig3]
    return render(request,"main/four_six.html",{"chart":charts,"form":form})


def bokeh(request):
    classes = Class.objects.all().values()
    student = Student.objects.all().values()
    lesson = Lesson.objects.all().values()
    s = pd.DataFrame(student)
    c = pd.DataFrame(classes)
    l = pd.DataFrame(lesson)



    merged = pd.merge(
        s,
        c,
        left_on="class_id_id",
        right_on="id",
        how="right")
    group = merged.groupby("name_y")["name_x"].count().reset_index(name="students_count")
    p1 = figure(x_range=group["name_y"].tolist(),title="count by class", x_axis_label="class name", y_axis_label="num of students")
    p1.line(group["name_y"], group["students_count"], line_width=2)


    p2 = figure(title="Depend num of students on average mark", x_axis_label="number_of_students", y_axis_label="average_mark")
    p2.hbar(y=c["average_mark"],right=c["number_of_students"], height=0.5)


    terms = l.groupby("term").agg(max=("credits", "max"),mean = ("credits", "mean"),min = ("credits", "min")).reset_index()
    p3 = figure(title="max credits by each term", x_axis_label="term", y_axis_label="max credits")
    p3.vbar(x=terms["term"], top = terms["max"], width=0.5)


    first3 = c.sort_values("average_mark",ascending = 0).head(3)[["name","average_mark"]]
    p4 = figure(x_range=first3["name"].tolist(),title="max credits by each ter", x_axis_label="term", y_axis_label="max credits")
    p4.vbar(x=first3["name"], top = first3["average_mark"], width=0.5)


    terms = l.groupby("term").agg(max=("credits", "max"),mean = ("credits", "mean"),min = ("credits", "min")).reset_index()
    p5 = figure(title="mix credits by each term", x_axis_label="term", y_axis_label="mix credits")
    p5.scatter(x=terms["term"], y = terms["min"],size = 10)
    

    six = l.groupby("term")[["credits"]].sum().reset_index()
    p6 = figure(title="sum of credits by term", x_axis_label="term", y_axis_label="sum of credits")
    p6.line(six["term"], six["credits"], line_width=2)


    plots = [p1,p2,p3,p4,p5,p6]
    script, divs = components(plots)
    resources = CDN.render()
    return render(request, "main/bokeh_dash.html", {"script": script,"divs": divs,"resources": resources})
