#from django.http import response
#from bokeh.models import ColumnarDataSource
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
from django.db.models import Count,Min,Max,Avg, Sum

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



def main_menu(request):
    urls = [
    'main_menu',
    'get_count',
    'get_insert_student',
    'get_insert_class',
    'get_insert_lesson',
    'get_insert_lesson_time',
    'get_insert_room',
    'get_insert_teacher',
    'get_insert_shedule',
    'plotly',
    'bokeh',
    'thread'
]
    return render(request, "main/main.html",{"urls":urls})


@api_view(['GET','POST'])
def get_insert_Student(request):
    if request.method == 'GET':
        return Response(StudentSerializer(uow.student.get_all(),many = True).data)
    else:
        is_many = isinstance(request.data,list)
        serializer = StudentSerializer(data=request.data,many = is_many)
        if serializer.is_valid():
            data = serializer.validated_data
            if is_many:
                res = [uow.student.add(**item) for item in data]
            else:
                res = uow.student.add(**data)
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












@api_view(['GET','POST'])
def get_insert_Class(request):
    if request.method == 'GET':
        return Response(ClassSerializer(uow.klass.get_all(),many = True).data)
    else:
        is_many = isinstance(request.data,list)
        serializer = ClassSerializer(data=request.data,many = is_many)
        if serializer.is_valid():
            data = serializer.validated_data
            if is_many:
                res = [uow.klass.add(**item) for item in data]
            else:
                res = uow.klass.add(**data)
            return Response(True,status = 201)
        else:
            return Response(serializer.errors,status = 400)

@api_view(['GET','DELETE','PUT'])
def get_delete_update_Class_by_id(request,id):
    if request.method == 'GET':
        return Response(ClassSerializer(uow.klass.get_by_id(id)).data)
    elif request.method == 'DELETE':
        return Response(uow.klass.delete_by_id(id))
    else:
        is_many = isinstance(request.data,list)
        serializer = ClassSerializer(data=request.data,many = is_many)
        if serializer.is_valid():
            data = serializer.validated_data
            if is_many:
                res = [uow.klass.add(**item) for item in data]
            else:
                result = uow.klass.update_by_id(id,data)
            return Response(result,status = 200)
        else:
            return Response(serializer.errors,status = 400)


    


@api_view(['GET','POST'])
def get_insert_Lesson(request):
    if request.method == 'GET':
        return Response(LessonSerializer(uow.lesson.get_all(), many=True).data)
    else:
        is_many = isinstance(request.data,list)
        serializer = LessonSerializer(data=request.data,many = is_many)
        if serializer.is_valid():
            data = serializer.validated_data
            if is_many:
                res = [uow.lesson.add(**item) for item in data]
            else:
                res = uow.lesson.add(**data)
            return Response(res, status=201)
        return Response(serializer.errors, status=400)

@api_view(['GET','DELETE','PUT'])
def get_delete_update_Lesson_by_id(request,id):
    if request.method == 'GET':
        return Response(LessonSerializer(uow.lesson.get_by_id(id)).data)
    elif request.method == 'DELETE':
        return Response(uow.lesson.delete_by_id(id))
    else:
        serializer = LessonSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            res = uow.lesson.update_by_id(id, data)
            return Response(res, status=200)
        else:
            return Response(serializer.errors, status=400)









@api_view(['GET','POST'])
def get_insert_Lesson_time(request):
    if request.method == 'GET':
        return Response(LessonTimeSerializer(uow.lessontime.get_all(), many=True).data)
    else:
        is_many = isinstance(request.data,list)
        serializer = LessonTimeSerializer(data=request.data,many = is_many)
        if serializer.is_valid():
            data = serializer.validated_data
            if is_many:
                res = [uow.lessontime.add(**item) for item in data]
            else:
                res = uow.lessontime.add(**data)
            return Response(res, status=201)
        return Response(serializer.errors, status=400)

@api_view(['GET','DELETE','PUT'])
def get_delete_update_Lesson_time_by_id(request,id):
    if request.method == 'GET':
        return Response(LessonTimeSerializer(uow.lessontime.get_by_id(id)).data)
    elif request.method == 'DELETE':
        return Response(uow.lessontime.delete_by_id(id))
    else:
        serializer = LessonTimeSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            res = uow.lessontime.update_by_id(id, data)
            return Response(res, status=200)
        return Response(serializer.errors, status=400)









@api_view(['GET','POST'])
def get_insert_Room(request):
    if request.method == 'GET':
        return Response(RoomSerializer(uow.room.get_all(), many=True).data)

    is_many = isinstance(request.data, list)
    serializer = RoomSerializer(data=request.data, many=is_many)

    if serializer.is_valid():
        data = serializer.validated_data
        if is_many:
            res = [uow.room.add(**item) for item in data]
        else:
            res = uow.room.add(**data)
        return Response(res, status=201)

    return Response(serializer.errors, status=400)

@api_view(['GET','DELETE','PUT'])
def get_delete_update_Room_by_id(request,id):
    if request.method == 'GET':
        return Response(RoomSerializer(uow.room.get_by_id(id)).data)
    elif request.method == 'DELETE':
        return Response(uow.room.delete_by_id(id))
    else:
        serializer = RoomSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            res = uow.room.update_by_id(id, data)
            return Response(res, status=200)
        return Response(serializer.errors, status=400)













@api_view(['GET','POST'])
def get_insert_Teacher(request):
    if request.method == 'GET':
        return Response(TeacherSerializer(uow.teacher.get_all(), many=True).data)

    is_many = isinstance(request.data, list)
    serializer = TeacherSerializer(data=request.data, many=is_many)

    if serializer.is_valid():
        data = serializer.validated_data
        if is_many:
            res = [uow.teacher.add(**item) for item in data]
        else:
            res = uow.teacher.add(**data)
        return Response(res, status=201)

    return Response(serializer.errors, status=400)


@api_view(['GET','DELETE','PUT'])
def get_delete_update_Teacher_by_id(request, id):
    if request.method == 'GET':
        return Response(TeacherSerializer(uow.teacher.get_by_id(id)).data)
    elif request.method == 'DELETE':
        return Response(uow.teacher.delete_by_id(id))
    else:
        serializer = TeacherSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            res = uow.teacher.update_by_id(id, data)
            return Response(res, status=200)
        return Response(serializer.errors, status=400)





@api_view(['GET','POST'])
def get_insert_Shedule(request):
    if request.method == 'GET':
        return Response(SheduleSerializer(uow.shedule.get_all(), many=True).data)

    is_many = isinstance(request.data, list)
    serializer = SheduleSerializer(data=request.data, many=is_many)

    if serializer.is_valid():
        data = serializer.validated_data
        if is_many:
            res = [uow.shedule.add(**item) for item in data]
        else:
            res = uow.shedule.add(**data)
        return Response(res, status=201)

    return Response(serializer.errors, status=400)

@api_view(['GET', 'PUT', 'DELETE'])
def get_delete_update_Shedule_by_id(request, id):
    if request.method == 'GET':
        return Response(SheduleSerializer(uow.shedule.get_by_id(id)).data)
    elif request.method == 'PUT':
        serializer = SheduleSerializer(data=request.data)
        if serializer.is_valid():
            data = serializer.validated_data
            res = uow.shedule.update_by_id(id, data)
            return Response(res, status=200)
        return Response(serializer.errors, status=400)
    else:
        return Response(uow.shedule.delete_by_id(id))



def first_q(request):
    student = Student.objects.select_related('class_id').values("class_id__name").annotate(students_count = Count('class_id__name'))
    df = pd.DataFrame(student)
    



    fig = px.pie(df, names="class_id__name", values="students_count", title="Student count in each class")

    chart = fig.to_html()
    return render(request,"main/first.html",{"chart":chart})


def second_q(request):
    shedule = Shedule.objects.values('day').annotate(num_of_lessons = Count("lesson_id"))
    
    

    

    df = pd.DataFrame(shedule)
    fig = px.bar(df, x="day", y="num_of_lessons", title="lessons each day", labels={"day": "day", "num_of_lessons": "lessons"})
    fig.update_traces(width=0.5).to_html()
    


    chart = fig.to_html()
    return render(request,"main/second.html",{"chart":chart,"shedule":shedule})


def third_q(request):
    


    
    #shedule = Shedule.objects.select_related('room_id','time_id').values('day','time_id__start_time','room_id__number_of_room')

    

    func = request.GET.get('func')
    if func == None:
        func = "min"

    
    lesson = Lesson.objects.values("term").annotate(min = Min("credits"),avg = Avg("credits"),max = Max("credits"))    

    df3 = pd.DataFrame(lesson)
    if df3.empty:
        fig = px.bar(x=[0], y=[0], title="No data")
        terms = []
    else:
        terms = df3

        fig = px.bar(
            terms,
            x="term",
            y=func,
            title=f"{func} credits of each term",
            color_discrete_sequence=['blue'],
            
        )
        




        terms = terms.to_dict(orient="records")

    chart1 = fig.to_html()
    return render(request,"main/third.html",{"data": terms,"chart":chart1})




def plotly(request):

    #11111111111111111111111111
    student = Student.objects.select_related('class_id').values("class_id__name").annotate(students_count = Count('class_id__name'))
    df1 = pd.DataFrame(student)
    fig1 = px.pie(df1, names="class_id__name", values="students_count", title="Student count in each class").to_html()

    #22222222222222222222222222 add by classes DONE
    classes = Class.objects.all()
    clas = request.GET.get("class_name")
    if clas:
        shedul = Shedule.objects.filter(class_id = int(clas)).values('day').annotate(num_of_lessons = Count("lesson_id"))
    else:
        shedul = Shedule.objects.values('day').annotate(num_of_lessons = Count("lesson_id"))
    df2 = pd.DataFrame(shedul)
    if df2.empty:
        fig2 = px.bar(x=[0], y=[0], title="No data")
    else:
        fig2 = px.bar(df2, x="day", y="num_of_lessons", title="lessons each day", labels={"day": "day", "num_of_lessons": "lessons"})
        fig2.update_traces(width=0.5)
    fig2 = fig2.to_html()

    #33333333333333333333333333 choose min avg max DONE
    func = request.GET.get('func')
    if func == None:
        func = "min"

    
    lesson = Lesson.objects.values("term").annotate(min = Min("credits"),avg = Avg("credits"),max = Max("credits"))    

    df3 = pd.DataFrame(lesson)
    df3['term'] = df3['term'].astype(str)
    if df3.empty:
        fig3 = px.bar(x=[0], y=[0], title="No data")
        terms = []
    else:
        terms = df3

        fig3 = px.scatter(
            terms,
            x="term",
            y=func,
            title=f"{func} credits of each term" ,size = func
        )
        
        terms = terms.to_dict(orient="records")
        fig3 = fig3.to_html()

   
    #44444444444444444444444444 do stg and add slider min classes DONE
    min_room = request.GET.get("min_room")
   
   
    room = Room.objects.values('floor').annotate(num_of_room = Count('id'))
    if min_room:
        room = room.filter(num_of_room__gte = int(min_room))
    df4 = pd.DataFrame(room)
    if df4.empty:
        fig4 = px.bar(df4,y = [0],x = [0],title = "No data")
        fig4 = fig4.to_html()
    else:
        df4['floor'] = df4["floor"].astype(str)
        fig4 = px.bar(df4,y = 'floor',x = 'num_of_room',orientation='h',labels={"floor": "floor","num_of_room": "rooms"}).to_html()

    #55555555555555555555555555 add by floors DONE
    floors = Room.objects.values("floor").distinct()
    fs = request.GET.getlist("floor")
    if fs:
        fs_int = [int(f) for f in fs]
        shedule = Shedule.objects.select_related('room_id').filter(room_id__floor__in = fs_int)
        shedule = shedule.values('day','room_id__number_of_room').annotate(use_of_room=Count('room_id__number_of_room'))
    else:
        shedule = Shedule.objects.values('day','room_id__number_of_room').annotate(use_of_room=Count('room_id__number_of_room'))
    df5 = pd.DataFrame(shedule).astype(str)
    if df5.empty:
        fig5 = px.bar(df4,y = [0],x = [0],title = "No data").to_html()
        
    else:
        fig5 = px.density_heatmap(df5,y = 'day',x = 'room_id__number_of_room',z='use_of_room',  labels={"room_id__number_of_room": "Room Number","day": "Day of Week","use_of_room": "Number of Lessons"},).to_html()
    #facet_col delimiter for ex. floors
    #66666666666666666666666666 
    lesson = Lesson.objects.values('term').annotate(sum_of_credits = Sum('credits'))
    df6 = pd.DataFrame(lesson)
    df6['term'] = df6['term'].astype(str)
    if df6.empty:
        fig6= px.bar(x=[0], y=[0], title="No data").to_html()    
    else:     
        fig6 = px.line(df6,x = 'term',y = 'sum_of_credits',labels = {"term":"term","sum_of_credits":"sum of credits"},title = "sum of credits by term").to_html()




   

    
    charts = [fig1,fig2,fig3,fig4,fig5,fig6]
    return render(request,"main/plotly.html",{"chart":charts,"data":terms,"class":classes,"floors":floors})
import bokeh.models as bm
from bokeh.transform import cumsum
from bokeh.palettes import Category20
from bokeh.palettes import Viridis256 as virdis
def bokeh(request):
    classes = Class.objects.all().values()
    student = Student.objects.all().values()
    lesson = Lesson.objects.all().values()
    s = pd.DataFrame(student)
    c = pd.DataFrame(classes)
    l = pd.DataFrame(lesson)







    #11111111111111111111111111
    student = Student.objects.select_related('class_id').values("class_id__name").annotate(students_count = Count('class_id__name'))
    df1 = pd.DataFrame(student)
    df1['angle'] = df1['students_count']/df1['students_count'].sum() * 2*3.14
    df1['color'] = Category20[20][:len(df1)]
    p1 = figure(x_range=(-1,1), y_range=(-1,1),title="count by class")
    p1.wedge(x=0, y=0, radius=0.4,
        start_angle=cumsum('angle', include_zero=True), end_angle=cumsum('angle'),
        line_color="white", fill_color='color', legend_field='class_id__name', source=df1)
    p1.axis.axis_label = None
    p1.axis.visible = False
    p1.grid.grid_line_color = None

    #22222222222222222222222222 add by classes DONE
    classes = Class.objects.all()
    clas = request.GET.get("class_name")
    if clas:
        shedul = Shedule.objects.filter(class_id = int(clas)).values('day').annotate(num_of_lessons = Count("lesson_id"))
    else:
        shedul = Shedule.objects.values('day').annotate(num_of_lessons = Count("lesson_id"))
    df2 = pd.DataFrame(shedul)
    p2 = figure(title="lessons each day", x_axis_label="day", y_axis_label="lessons",x_range=df2["day"].tolist())
    p2.vbar(x=df2["day"], top=df2["num_of_lessons"])

    #33333333333333333333333333 choose min avg max DONE

    
    lesson = Lesson.objects.values("term").annotate(min = Min("credits"),avg = Avg("credits"),max = Max("credits"))    

    df3 = pd.DataFrame(lesson)
    df3['term'] = df3['term']
    terms = df3

    p3 = figure(title="max credits by each term", x_axis_label="term", y_axis_label="max credits")
    p3.hbar(y=terms["term"],right=terms["max"], height=0.2)
   
    #44444444444444444444444444 do stg and add slider min classes DONE
    clas = Class.objects.all().values('name','average_mark')
    df4 = pd.DataFrame(clas)
    p4 = figure(x_range=df4["name"].tolist(),title="average mark of class", x_axis_label="class", y_axis_label="average mark")
    p4.vbar(x=df4["name"], top = df4["average_mark"], width=0.5)

    #55555555555555555555555555 add by floors DONE
    shedule = Shedule.objects.values('day', 'room_id__number_of_room').annotate(use_of_room=Count('room_id__number_of_room'))

    df5 = pd.DataFrame(shedule)
    df5['room_id__number_of_room'] = df5['room_id__number_of_room'].astype(str)
    df5['day'] = df5['day'].astype(str)

    mapper = bm.LinearColorMapper(palette=virdis,low=df5['use_of_room'].min(),high=df5['use_of_room'].max())

    source = bm.ColumnDataSource(df5)

    p5 = figure(title="Using intensity of rooms",x_range=list(df5['room_id__number_of_room'].unique()),y_range=list(df5['day'].unique()))

    p5.rect(x='room_id__number_of_room',y='day',width=1,height=1,source=source,fill_color={'field': 'use_of_room', 'transform': mapper},line_color='black')
    color_bar = bm.ColorBar(color_mapper=mapper, major_label_text_font_size="8px")
    p5.add_layout(color_bar, "right")

    #66666666666666666666666666 
    lesson = Lesson.objects.values('term').annotate(sum_of_credits = Sum('credits'))
    df6 = pd.DataFrame(lesson)
    df6['term'] = df6['term'].astype(str)
    p6 = figure(title="sum of credits by term", x_axis_label="term", y_axis_label="sum of credits")
    p6.line(df6["term"], df6["sum_of_credits"], line_width=2)
















    plots = [p1,p2,p3,p4,p5,p6]
    script, divs = components(plots)
    resources = CDN.render()
    return render(request, "main/bokeh_dash.html", {"script": script,"divs": divs,"resources": resources})








from concurrent.futures import ThreadPoolExecutor
import time
import requests
from threading import Thread
from django.db import close_old_connections
def run_query():
    return Student.objects.all()

def task(_):
    close_old_connections()
    try:
        return run_query()
    finally:
        close_old_connections()

def fetch(_):
    return requests.get('https://vns.lpnu.ua/login/index.php')

def testparalel(workers):
        start2 = time.time()
        pool = ThreadPoolExecutor(max_workers=workers)
        list(pool.map(task, range(20))) 
        end2 = time.time()
        second = end2 - start2
        return second

def showthreads(request):
    x_p = []
    y_p = []
    start = time.time()
    task(1)
    end = time.time()
    first = end - start
    #fig = px.line(x = x,y = y,title = "Without paralel")
    
    pool = ThreadPoolExecutor(max_workers=10)
    y_p = list(pool.map(testparalel, [1,2,3,4,5,6,7,8,9,10])) 
    for i in range(1,11):
        x_p.append(i)
        #y_p.append(testparalel(i))
        
    end2 = time.time()  
    second = end2-start
       
    
    fig = px.line(x = x_p,y = y_p,title = "With paralel",labels={"x":"threads","y":"time"})
    return render(request, "main/thread.html", {
        "data1": first,
        "data2": second,
        "chart": fig.to_html()
    })
