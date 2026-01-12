from django.urls import path
from .views import *
#get_Student,insert_Student,update_Student,delete_Student,get_Student_by_id,get_Report

urlpatterns = [
    path('getcount',get_Report,name = 'get_count'),
    path('',main_menu,name = 'main_menu'),

    path('student',get_insert_Student,name = 'get_insert_student'),
    path('student/<int:id>',get_delete_update_Student_by_id,name='get_delete_update_student_by_id'),
    #path('students/insert',insert_Student,name = 'insert_student'),
    #path('students/update/<int:id>',update_Student,name = 'update_student'),
    #path('students/delete/<int:id>',delete_Student,name = 'delete_student'),

    path('class',get_insert_Class,name = 'get_insert_class'),
    path('class/<int:id>',get_delete_update_Class_by_id,name='get_delete_update_class_by_id'),

    path('lesson',get_insert_Lesson,name = 'get_insert_lesson'),
    path('lesson/<int:id>',get_delete_update_Lesson_by_id,name='get_delete_update_lesson_by_id'),

    path('lesson_time', get_insert_Lesson_time, name='get_insert_lesson_time'),
    path('lesson_time/<int:id>', get_delete_update_Lesson_time_by_id, name='get_delete_update_lesson_time_by_id'),

    path('room', get_insert_Room, name='get_insert_room'),
    path('room/<int:id>', get_delete_update_Room_by_id, name='get_delete_update_room_by_id'),

    path('teacher', get_insert_Teacher, name='get_insert_teacher'),
    path('teacher/<int:id>', get_delete_update_Teacher_by_id, name='get_delete_update_teacher_by_id'),

    path('shedule', get_insert_Shedule, name='get_insert_shedule'),
    path('shedule/<int:id>', get_delete_update_Shedule_by_id, name='get_delete_update_shedule_by_id'),

    path('plotly',plotly,name="plotly"),

    path('bokeh',bokeh,name='bokeh'),

    path('thread',showthreads,name='thread')

    ]