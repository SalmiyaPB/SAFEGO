from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect, get_object_or_404
from transport.models import Driver, Route, Bus, Student, Announcement, Parent
from django.utils import timezone
from datetime import date, datetime, timedelta


@login_required
def admin_dashboard(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    if request.method == "POST":
        title = request.POST.get('title')
        content = request.POST.get('content')
        if title and content:
            Announcement.objects.create(title=title, content=content)
        return redirect('admin_dashboard')

    context = {
        'total_buses': Bus.objects.count(),
        'total_drivers': Driver.objects.count(),
        'total_routes': Route.objects.count(),
        'total_students': Student.objects.count(),
        'announcements': Announcement.objects.filter(
            date_posted__gte=timezone.now() - timedelta(hours=24)
        ).order_by('-date_posted')
    }

    return render(request, 'dashboard/admin_dashboard.html', context)

@login_required
def driver_dashboard(request):
    if request.user.profile.role != "DRIVER":
        return redirect('home')

    # Get the bus assigned to this driver
    # Assuming Driver model is linked to User, and Bus has a foreign key to Driver
    try:
        driver_profile = Driver.objects.get(user=request.user)
        bus = Bus.objects.filter(driver=driver_profile).first()
    except Driver.DoesNotExist:
        bus = None

    students_with_attendance = []
    if bus:
        students = Student.objects.filter(bus=bus)
        for student in students:
            attendance = Attendance.objects.filter(student=student, date=date.today()).first()
            students_with_attendance.append({
                'student': student,
                'attendance': attendance
            })

    # Handle Attendance Marking
    if request.method == "POST":
        student_id = request.POST.get('student_id')
        action = request.POST.get('action')
        
        if student_id and action:
            student_obj = get_object_or_404(Student, id=student_id)
            
            # Get or create attendance record for today
            attendance_record, created = Attendance.objects.get_or_create(
                student=student_obj,
                date=date.today()
            )

            current_time = datetime.now().time()

            if action == 'pickup':
                attendance_record.pickup_time = current_time
            elif action == 'drop':
                attendance_record.drop_time = current_time
            elif action == 'undo_pickup':
                attendance_record.pickup_time = None
            elif action == 'undo_drop':
                attendance_record.drop_time = None
            
            attendance_record.save()
            return redirect('driver_dashboard')

    return render(request, 'dashboard/driver_dashboard.html', {
        'students_data': students_with_attendance,
        'bus': bus
    })
from transport.models import Attendance, Student

@login_required
def parent_dashboard(request):
    if request.user.profile.role != "PARENT":
        return redirect('home')

    # Get all students associated with this parent
    parent_links = Parent.objects.filter(user=request.user)
    students = [link.student for link in parent_links]
    
    # Get attendance for all linked students
    attendance_data = []
    for student in students:
        records = Attendance.objects.filter(student=student).order_by('-date')
        attendance_data.append({
            'student': student,
            'attendance': records
        })


    announcements = Announcement.objects.filter(
        date_posted__gte=timezone.now() - timedelta(hours=24)
    ).order_by('-date_posted')

    return render(request, 'dashboard/parent_dashboard.html', {
        'students_data': attendance_data,
        'announcements': announcements
    })



