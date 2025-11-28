from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import *
from .serializer import *
# Create your views here.
from .repositories import UnitOfWork
from main import serializer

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



@api_view(['GET'])
def get_Student(request):
    return Response(StudentSerializer(uow.student.get_all(),many = True).data)
@api_view(['GET'])
def get_Student_by_id(request,id):
    return Response(StudentSerializer(uow.student.get_by_id(id)).data)
@api_view(['POST'])#insert
def insert_Student(request):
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

@api_view(['PUT'])#update
def update_Student(request,id):
    serializer = StudentSerializer(data=request.data)
    if serializer.is_valid():
        data = serializer.validated_data

        result = uow.student.update_by_id(id,data)
        return Response(result,status = 200)
    else:
        return Response(serializer.errors,status = 400)
@api_view(['DELETE'])
def delete_Student(request,id):
    return Response(uow.student.delete_by_id(id))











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
        data = serializer.validated_data
        res = uow.teacher.add(
            data.get("first_name"),
            data.get("last_name"),
            data.get("class_id"),
            data.get("phone"),
            data.get("email"),
            data.get("own_room_id")
        )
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