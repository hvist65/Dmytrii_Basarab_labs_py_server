from django.db.models import Max
from django.db.models.aggregates import Count
from main.models import Class, Student, Lesson, Lesson_time, Room, Teacher, Shedule

class StudentRepository():
    
    def get_all(self):
        return Student.objects.all()

    def get_by_id(self,id):
        try:
            return Student.objects.get(pk = id)
        except Student.DoesNotExist:
            return None

    def update_by_id(self,id,data):
        try:
            student = Student.objects.get(pk=id)
            #c = Class.objects.get(pk=data.class_id)

            student.name = data.get("name")
            student.surname = data.get("surname")
            student.class_id = data.get("class_id")
            student.phone = data.get("phone")
            student.email = data.get("email")
            student.save()
            return True
        except Student.DoesNotExist:
            return False
        except Class.DoesNotExist:
            return False
        

    def add(self,name,surname,class_id,phone,email):
        #try:
            #c = Class.objects.get(id = class_id)
        entity = Student(name=name,surname=surname,class_id=class_id,phone=phone,email=email)
        entity.save()
        return True
        #except Class.DoesNotExist:
            #return False

    def delete_by_id(self,id):
        try:
            needtodel = Student.objects.get(pk = id)
            needtodel.delete()
            return True
        except Student.DoesNotExist:
            return False

    def get_count(self):
        return Student.objects.aggregate(total_students = Count("id"))
        



class ClassRepository:
    
    def get_all(self):
        return Class.objects.all()
    
    def get_by_id(self, id):
        try:
            return Class.objects.get(pk=id)
        except Class.DoesNotExist:
            return None

    def update_by_id(self,id,data):
        try:
            klass = Class.objects.get(pk=id)
            #c = Class.objects.get(pk=data.class_id)

            klass.name = data.get("name")
            klass.number_of_students = data.get("number_of_students")
            klass.average_mark = data.get("average_mark")
            klass.save()
            return True
        except Class.DoesNotExist:
            return False


    def add(self,name, number_of_students, average_mark):
        entity = Class(name = name,number_of_students=number_of_students, average_mark=average_mark)
        entity.save()
        return True

    def delete_by_id(self,id):
        try:
            needtodel = Class.objects.get(pk = id)
            needtodel.delete()
            return True
        except Class.DoesNotExist:
            return False

    def get_count(self):
        return Class.objects.aggregate(total_classes = Count("id"))







class LessonRepository:
    def get_all(self):
        return Lesson.objects.all()

    def get_by_id(self,id):
        try:
            return Lesson.objects.get(pk = id)
        except Lesson.DoesNotExist:
            return None

    def update_by_id(self,id,data):
        try:
            lesson = Lesson.objects.get(pk=id)
            #c = Class.objects.get(pk=data.class_id)

            lesson.name = data.get("name")
            lesson.surname = data.get("credits")
            lesson.surname = data.get("term")
            lesson.save()
            return True
        except Lesson.DoesNotExist:
            return False

        

    def add(self,**kwargs):
        #try:
            #c = Class.objects.get(id = class_id)
        entity = Lesson.objects.create(**kwargs)
        entity.save()
        return True
        #except Class.DoesNotExist:
            #return False

    def delete_by_id(self,id):
        try:
            needtodel = Lesson.objects.get(pk = id)
            needtodel.delete()
            return True
        except Lesson.DoesNotExist:
            return False

    def get_count(self):
        return Lesson.objects.aggregate(total_lessons = Count("id"))





class LessonTimeRepository:
    def get_all(self):
        return Lesson_time.objects.all()

    def get_by_id(self, id):
        try:
            return Lesson_time.objects.get(pk=id)
        except Lesson_time.DoesNotExist:
            return None

    def update_by_id(self, id, data):
        try:
            lt = Lesson_time.objects.get(pk=id)

            lt.start_time = data.get("start_time")
            lt.end_time = data.get("end_time")

            lt.save()
            return True
        except Lesson_time.DoesNotExist:
            return False

    def add(self, **kwargs):
        entity = Lesson_time.objects.create(**kwargs)
        entity.save()
        return True

    def delete_by_id(self, id):
        try:
            Lesson_time.objects.get(pk=id).delete()
            return True
        except Lesson_time.DoesNotExist:
            return False

    def get_count(self):
        return Lesson_time.objects.aggregate(total_lesson_times = Count("id"))





class RoomRepository:
    def get_all(self):
        return Room.objects.all()

    def get_by_id(self, id):
        try:
            return Room.objects.get(pk=id)
        except Room.DoesNotExist:
            return None

    def update_by_id(self, id, data):
        try:
            room = Room.objects.get(pk=id)

            room.number_of_room = data.get("number_of_room")
            room.floor = data.get("floor")

            room.save()
            return True
        except Room.DoesNotExist:
            return False

    def add(self, **kwargs):
        entity = Room.objects.create(**kwargs)
        entity.save()
        return True

    def delete_by_id(self, id):
        try:
            Room.objects.get(pk=id).delete()
            return True
        except Room.DoesNotExist:
            return False

    def get_count(self):
        return Room.objects.aggregate(total_rooms = Count("id"))









class TeacherRepository:
    def get_all(self):
        return Teacher.objects.all()

    def get_by_id(self, id):
        try:
            return Teacher.objects.get(pk=id)
        except Teacher.DoesNotExist:
            return None

    def update_by_id(self, id, data):
        try:
            t = Teacher.objects.get(pk=id)

            t.first_name = data.get("first_name")
            t.last_name = data.get("last_name")

            class_id = data.get("class_id")
            if class_id:
                t.class_id = Class.objects.get(pk=class_id)

            room_id = data.get("own_room_id")
            if room_id:
                t.own_room_id = Room.objects.get(pk=room_id)

            t.phone = data.get("phone")
            t.email = data.get("email")

            t.save()
            return True
        except (Teacher.DoesNotExist, Class.DoesNotExist, Room.DoesNotExist):
            return False

    def add(self, **kwargs):
        entity = Teacher.objects.create(**kwargs)
        entity.save()
        return True

    def delete_by_id(self, id):
        try:
            Teacher.objects.get(pk=id).delete()
            return True
        except Teacher.DoesNotExist:
            return False

    def get_count(self):
        return Teacher.objects.aggregate(total_teachers = Count("id"))









class SheduleRepository:
    def get_all(self):
        return Shedule.objects.all()

    def get_by_id(self, id):
        try:
            return Shedule.objects.get(pk=id)
        except Shedule.DoesNotExist:
            return None

    def update_by_id(self, id, data):
        try:
            s = Shedule.objects.get(pk=id)

            s.day = data.get("day")

            if data.get("lesson_id"):
                s.lesson_id = Lesson.objects.get(pk=data.get("lesson_id"))

            if data.get("class_id"):
                s.class_id = Class.objects.get(pk=data.get("class_id"))

            if data.get("teacher_id"):
                s.teacher_id = Teacher.objects.get(pk=data.get("teacher_id"))

            if data.get("room_id"):
                s.room_id = Room.objects.get(pk=data.get("room_id"))

            if data.get("time_id"):
                s.time_id = Lesson_time.objects.get(pk=data.get("time_id"))

            s.save()
            return True

        except (Shedule.DoesNotExist,
                Lesson.DoesNotExist,
                Class.DoesNotExist,
                Teacher.DoesNotExist,
                Room.DoesNotExist,
                Lesson_time.DoesNotExist):
            return False

    def add(self, **kwargs):
        entity = Shedule.objects.create(**kwargs)
        entity.save()
        return True

    def delete_by_id(self, id):
        try:
            Shedule.objects.get(pk=id).delete()
            return True
        except Shedule.DoesNotExist:
            return False

    def get_count(self):
        return Shedule.objects.aggregate(total_schedules = Count("id"))









class UnitOfWork:
    def __init__(self):
        self.student=StudentRepository()
        self.klass = ClassRepository()
        self.lesson = LessonRepository()
        self.lessontime = LessonTimeRepository()
        self.room = RoomRepository()
        self.teacher = TeacherRepository()
        self.shedule = SheduleRepository()