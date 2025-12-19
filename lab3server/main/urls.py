from django.urls import path
from .views import *
#get_Student,insert_Student,update_Student,delete_Student,get_Student_by_id,get_Report

urlpatterns = [
    path('getcount',get_Report,name = 'get_count'),

    path('students',get_insert_Student,name = 'get_student'),
    path('students/<int:id>',get_delete_update_Student_by_id,name='get_delete_update_student_by_id'),
    #path('students/insert',insert_Student,name = 'insert_student'),
    #path('students/update/<int:id>',update_Student,name = 'update_student'),
    #path('students/delete/<int:id>',delete_Student,name = 'delete_student'),

    path('class/get',get_Class,name = 'get_class'),
    path('class/get/<int:id>',get_Class_by_id,name='get_class_by_id'),
    path('class/insert',insert_Class,name = 'insert_class'),
    path('class/update/<int:id>',update_Class,name = 'update_class'),
    path('class/delete/<int:id>',delete_Class,name = 'delete_class'),

    path('lesson/get', get_Lesson, name='get_lesson'),
    path('lesson/get/<int:id>', get_Lesson_by_id, name='get_lesson_by_id'),
    path('lesson/insert', insert_Lesson, name='insert_lesson'),
    path('lesson/update/<int:id>', update_Lesson, name='update_lesson'),
    path('lesson/delete/<int:id>', delete_Lesson, name='delete_lesson'),

    path('lesson_time/get', get_Lesson_time, name='get_lessontime'),
    path('lesson_time/get/<int:id>', get_Lesson_time_by_id, name='get_lessontime_by_id'),
    path('lesson_time/insert', insert_Lesson_time, name='insert_lessontime'),
    path('lesson_time/update/<int:id>', update_Lesson_time, name='update_lessontime'),
    path('lesson_time/delete/<int:id>', delete_Lesson_time, name='delete_lessontime'),

    path('room/get', get_Room, name='get_room'),
    path('room/get/<int:id>', get_Room_by_id, name='get_room_by_id'),
    path('room/insert', insert_Room, name='insert_room'),
    path('room/update/<int:id>', update_Room, name='update_room'),
    path('room/delete/<int:id>', delete_Room, name='delete_room'),

    path('teacher/get', get_Teacher, name='get_teacher'),
    path('teacher/get/<int:id>', get_Teacher_by_id, name='get_teacher_by_id'),
    path('teacher/insert', insert_Teacher, name='insert_teacher'),
    path('teacher/update/<int:id>', update_Teacher, name='update_teacher'),
    path('teacher/delete/<int:id>', delete_Teacher, name='delete_teacher'),

    path('shedule/get', get_Shedule, name='get_shedule'),
    path('shedule/get/<int:id>', get_Shedule_by_id, name='get_shedule_by_id'),
    path('shedule/insert', insert_Shedule, name='insert_shedule'),
    path('shedule/update/<int:id>', update_Shedule, name='update_shedule'),
    path('shedule/delete/<int:id>', delete_Shedule, name='delete_shedule'),

    path('first',first_q,name = "first"),
    path('second',second_q,name = "second"),
    path('third',third_q,name = "third"),
    path('fourth',fourth_sixth_q,name="fourtosix"),

    path('bokeh',bokeh,name='bokeh'),

    ]