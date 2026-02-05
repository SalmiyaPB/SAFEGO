from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import BusForm
from datetime import date
from .models import Bus, Student, Attendance, Route, Parent, BusStop
from .forms import RouteForm, StudentForm, ParentForm, BusStopForm


@login_required
def bus_list(request):
    buses = Bus.objects.all()
    return render(request, 'transport/bus_list.html', {'buses': buses})


@login_required
def add_bus(request):
    form = BusForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_bus')
    buses = Bus.objects.all()
    return render(request, 'transport/add_bus.html', {'form': form, 'buses': buses})


@login_required
def edit_bus(request, id):
    bus = get_object_or_404(Bus, id=id)
    form = BusForm(request.POST or None, instance=bus)
    if form.is_valid():
        form.save()
        return redirect('add_bus')
    buses = Bus.objects.all()
    return render(request, 'transport/add_bus.html', {'form': form, 'buses': buses, 'edit_mode': True})


@login_required
def delete_bus(request, id):
    bus = get_object_or_404(Bus, id=id)
    bus.delete()
    return redirect('add_bus')


@login_required
def mark_attendance(request):
    if request.user.profile.role != "DRIVER":
        return redirect('home')

    bus = Bus.objects.filter(driver__user=request.user).first()

    if not bus:
        return render(request, 'transport/mark_attendance.html', {
            'error': 'No bus assigned to you.'
        })

    students = Student.objects.filter(bus=bus)

    if request.method == "POST":
        student_id = request.POST.get('student_id')
        student = get_object_or_404(Student, id=student_id)

        Attendance.objects.update_or_create(
            student=student,
            date=date.today(),
            defaults={'entered_bus': True}
        )

        return redirect('mark_attendance')

    return render(request, 'transport/mark_attendance.html', {
        'students': students
    })


@login_required
def add_route(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = RouteForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_route')

    routes = Route.objects.all()
    return render(request, 'transport/add_route.html', {'form': form, 'routes': routes})


@login_required
def edit_route(request, id):
    route = get_object_or_404(Route, id=id)
    form = RouteForm(request.POST or None, instance=route)
    if form.is_valid():
        form.save()
        return redirect('add_route')
    routes = Route.objects.all()
    return render(request, 'transport/add_route.html', {'form': form, 'routes': routes, 'edit_mode': True})


@login_required
def delete_route(request, id):
    route = get_object_or_404(Route, id=id)
    route.delete()
    return redirect('add_route')


@login_required
def add_student(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_student')

    students = Student.objects.all()
    return render(request, 'transport/add_student.html', {'form': form, 'students': students})


@login_required
def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    form = StudentForm(request.POST or None, instance=student)
    if form.is_valid():
        form.save()
        return redirect('add_student')
    students = Student.objects.all()
    return render(request, 'transport/add_student.html', {'form': form, 'students': students, 'edit_mode': True})


@login_required
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('add_student')


@login_required
def add_parent(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = ParentForm(request.POST or None)
    if form.is_valid():
        user = form.cleaned_data.get('user')
        new_username = form.cleaned_data.get('new_parent_username')
        new_password = form.cleaned_data.get('new_parent_password')

        if not user:
            # Create new user
            from django.contrib.auth.models import User
            from accounts.models import Profile
            user = User.objects.create_user(username=new_username, password=new_password)
            Profile.objects.update_or_create(user=user, defaults={'role': 'PARENT'})

        # Link to student
        student = form.cleaned_data.get('student')
        Parent.objects.get_or_create(user=user, student=student)
        
        return redirect('add_parent')

    parents = Parent.objects.all()
    return render(request, 'transport/add_parent.html', {'form': form, 'parents': parents})


@login_required
def edit_parent(request, id):
    parent = get_object_or_404(Parent, id=id)
    form = ParentForm(request.POST or None, instance=parent)
    if form.is_valid():
        # Update user link if changed
        user = form.cleaned_data.get('user')
        if user:
            parent.user = user
        
        parent.student = form.cleaned_data.get('student')
        parent.save()
        return redirect('add_parent')
    
    parents = Parent.objects.all()
    return render(request, 'transport/add_parent.html', {'form': form, 'parents': parents, 'edit_mode': True})


@login_required
def delete_parent(request, id):
    parent = get_object_or_404(Parent, id=id)
    parent.delete()
    return redirect('add_parent')


@login_required
def add_bus_stop(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = BusStopForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_bus_stop')

    bus_stops = BusStop.objects.all()
    return render(request, 'transport/add_bus_stop.html', {'form': form, 'bus_stops': bus_stops})


@login_required
def edit_bus_stop(request, id):
    bus_stop = get_object_or_404(BusStop, id=id)
    form = BusStopForm(request.POST or None, instance=bus_stop)
    if form.is_valid():
        form.save()
        return redirect('add_bus_stop')
    bus_stops = BusStop.objects.all()
    return render(request, 'transport/add_bus_stop.html', {'form': form, 'bus_stops': bus_stops, 'edit_mode': True})


@login_required
def delete_bus_stop(request, id):
    bus_stop = get_object_or_404(BusStop, id=id)
    bus_stop.delete()
    return redirect('add_bus_stop')
# Create your views here.
