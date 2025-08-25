from django.contrib import admin
from .models import Course, Enrollment, Attendance, Grade

@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ('code', 'name', 'credits', 'semester', 'year')
    list_filter = ('semester', 'year', 'credits')
    search_fields = ('code', 'name')
    ordering = ('semester', 'code')

@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ('student', 'course', 'enrollment_date', 'is_active')
    list_filter = ('is_active', 'enrollment_date', 'course')
    search_fields = ('student__username', 'student__first_name', 'student__last_name', 'course__code')
    date_hierarchy = 'enrollment_date'

@admin.register(Attendance)
class AttendanceAdmin(admin.ModelAdmin):
    list_display = ('get_student', 'get_course', 'date', 'status')
    list_filter = ('status', 'date', 'enrollment__course')
    search_fields = ('enrollment__student__username', 'enrollment__course__code')
    date_hierarchy = 'date'
    
    def get_student(self, obj):
        return obj.enrollment.student.get_full_name() or obj.enrollment.student.username
    get_student.short_description = 'Student'
    
    def get_course(self, obj):
        return obj.enrollment.course.code
    get_course.short_description = 'Course'

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('get_student', 'get_course', 'assessment_name', 'score', 'grade', 'date_graded')
    list_filter = ('grade', 'assessment_type', 'date_graded', 'enrollment__course')
    search_fields = ('enrollment__student__username', 'enrollment__course__code', 'assessment_name')
    date_hierarchy = 'date_graded'
    
    def get_student(self, obj):
        return obj.enrollment.student.get_full_name() or obj.enrollment.student.username
    get_student.short_description = 'Student'
    
    def get_course(self, obj):
        return obj.enrollment.course.code
    get_course.short_description = 'Course'
