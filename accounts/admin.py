from django.contrib import admin
from django.contrib.auth.models import User
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import StudentProfile

class StudentProfileInline(admin.StackedInline):
    model = StudentProfile
    can_delete = False
    verbose_name_plural = 'Student Profile'

class UserAdmin(BaseUserAdmin):
    inlines = (StudentProfileInline,)
    list_display = ('username', 'email', 'first_name', 'last_name', 'is_staff', 'get_student_id')
    
    def get_student_id(self, obj):
        try:
            return obj.student_profile.student_id
        except StudentProfile.DoesNotExist:
            return 'N/A'
    get_student_id.short_description = 'Student ID'

admin.site.unregister(User)
admin.site.register(User, UserAdmin)

@admin.register(StudentProfile)
class StudentProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_id', 'enrollment_date')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'student_id')
    list_filter = ('enrollment_date',)
