from django.db import models
from django.contrib.auth.models import User

class Course(models.Model):
    name = models.CharField(max_length=200)
    code = models.CharField(max_length=20, unique=True)
    description = models.TextField(blank=True)
    credits = models.PositiveIntegerField(default=3)
    semester = models.CharField(max_length=50)
    year = models.PositiveIntegerField()
    
    def __str__(self):
        return f"{self.code} - {self.name}"
    
    class Meta:
        ordering = ['semester', 'code']

class Enrollment(models.Model):
    student = models.ForeignKey(User, on_delete=models.CASCADE, related_name='enrollments')
    course = models.ForeignKey(Course, on_delete=models.CASCADE, related_name='enrollments')
    enrollment_date = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('student', 'course')
    
    def __str__(self):
        return f"{self.student.username} - {self.course.code}"

class Attendance(models.Model):
    ATTENDANCE_STATUS = [
        ('present', 'Present'),
        ('absent', 'Absent'),
        ('late', 'Late'),
    ]
    
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='attendances')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=ATTENDANCE_STATUS)
    remarks = models.TextField(blank=True, null=True)
    
    class Meta:
        unique_together = ('enrollment', 'date')
        ordering = ['-date']
    
    def __str__(self):
        return f"{self.enrollment.student.username} - {self.enrollment.course.code} - {self.date} - {self.status}"

class Grade(models.Model):
    GRADE_CHOICES = [
        ('A+', 'A+ (90-100)'),
        ('A', 'A (85-89)'),
        ('A-', 'A- (80-84)'),
        ('B+', 'B+ (75-79)'),
        ('B', 'B (70-74)'),
        ('B-', 'B- (65-69)'),
        ('C+', 'C+ (60-64)'),
        ('C', 'C (55-59)'),
        ('C-', 'C- (50-54)'),
        ('D', 'D (40-49)'),
        ('F', 'F (Below 40)'),
    ]
    
    ASSESSMENT_TYPE = [
        ('assignment', 'Assignment'),
        ('quiz', 'Quiz'),
        ('midterm', 'Midterm Exam'),
        ('final', 'Final Exam'),
        ('project', 'Project'),
    ]
    
    enrollment = models.ForeignKey(Enrollment, on_delete=models.CASCADE, related_name='grades')
    assessment_type = models.CharField(max_length=20, choices=ASSESSMENT_TYPE)
    assessment_name = models.CharField(max_length=200)
    score = models.DecimalField(max_digits=5, decimal_places=2, help_text="Score out of 100")
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES, blank=True)
    date_graded = models.DateTimeField(auto_now_add=True)
    feedback = models.TextField(blank=True, null=True)
    
    def save(self, *args, **kwargs):
        if self.score >= 90:
            self.grade = 'A+'
        elif self.score >= 85:
            self.grade = 'A'
        elif self.score >= 80:
            self.grade = 'A-'
        elif self.score >= 75:
            self.grade = 'B+'
        elif self.score >= 70:
            self.grade = 'B'
        elif self.score >= 65:
            self.grade = 'B-'
        elif self.score >= 60:
            self.grade = 'C+'
        elif self.score >= 55:
            self.grade = 'C'
        elif self.score >= 50:
            self.grade = 'C-'
        elif self.score >= 40:
            self.grade = 'D'
        else:
            self.grade = 'F'
        
        super().save(*args, **kwargs)
    
    class Meta:
        ordering = ['-date_graded']
    
    def __str__(self):
        return f"{self.enrollment.student.username} - {self.enrollment.course.code} - {self.assessment_name} - {self.grade}"
