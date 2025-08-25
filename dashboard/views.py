from django.shortcuts import render, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.db.models import Avg, Count, Q
from datetime import date, timedelta
from .models import Enrollment, Attendance, Grade, Course

@login_required
def dashboard_view(request):
    """Main dashboard showing overview of student's academic status"""
    user = request.user

    enrollments = Enrollment.objects.filter(student=user, is_active=True).select_related('course')

    total_classes = Attendance.objects.filter(enrollment__student=user).count()
    present_classes = Attendance.objects.filter(
        enrollment__student=user, 
        status__in=['present', 'late']
    ).count()
    
    attendance_percentage = 0
    if total_classes > 0:
        attendance_percentage = round((present_classes / total_classes) * 100, 2)

    recent_grades = Grade.objects.filter(enrollment__student=user)[:5]

    grade_points = {
        'A+': 4.0, 'A': 4.0, 'A-': 3.7, 'B+': 3.3, 'B': 3.0, 
        'B-': 2.7, 'C+': 2.3, 'C': 2.0, 'C-': 1.7, 'D': 1.0, 'F': 0.0
    }
    
    all_grades = Grade.objects.filter(enrollment__student=user)
    if all_grades.exists():
        total_points = sum(grade_points.get(grade.grade, 0.0) for grade in all_grades)
        gpa = round(total_points / all_grades.count(), 2)
    else:
        gpa = 0.0

    upcoming_events = [
        {'name': 'Mathematics Quiz', 'date': date.today() + timedelta(days=3), 'course': 'MATH101'},
        {'name': 'Physics Project', 'date': date.today() + timedelta(days=7), 'course': 'PHY101'},
    ]
    
    context = {
        'enrollments': enrollments,
        'total_classes': total_classes,
        'present_classes': present_classes,
        'attendance_percentage': attendance_percentage,
        'recent_grades': recent_grades,
        'gpa': gpa,
        'upcoming_events': upcoming_events,
    }
    
    return render(request, 'dashboard/dashboard.html', context)

@login_required
def attendance_view(request):
    """Detailed attendance view"""
    user = request.user

    enrollments = Enrollment.objects.filter(student=user, is_active=True).select_related('course')
    
    attendance_data = []
    for enrollment in enrollments:
        attendances = Attendance.objects.filter(enrollment=enrollment).order_by('-date')

        total = attendances.count()
        present = attendances.filter(status__in=['present', 'late']).count()
        absent = attendances.filter(status='absent').count()
        
        percentage = 0
        if total > 0:
            percentage = round((present / total) * 100, 2)
        
        attendance_data.append({
            'course': enrollment.course,
            'total_classes': total,
            'present_classes': present,
            'absent_classes': absent,
            'percentage': percentage,
            'recent_attendances': attendances[:10]  
        })
    
    context = {
        'attendance_data': attendance_data,
    }
    
    return render(request, 'dashboard/attendance.html', context)

@login_required
def grades_view(request):
    """Detailed grades view"""
    user = request.user

    enrollments = Enrollment.objects.filter(student=user, is_active=True).select_related('course')
    
    grades_data = []
    for enrollment in enrollments:
        grades = Grade.objects.filter(enrollment=enrollment).order_by('-date_graded')

        avg_score = grades.aggregate(avg_score=Avg('score'))['avg_score'] or 0
        avg_score = round(avg_score, 2)
        
        grades_data.append({
            'course': enrollment.course,
            'grades': grades,
            'average_score': avg_score,
            'total_assessments': grades.count()
        })
    
    context = {
        'grades_data': grades_data,
    }
    
    return render(request, 'dashboard/grades.html', context)
