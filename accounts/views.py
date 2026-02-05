from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .forms import DriverCreationForm

from accounts.models import Profile
from transport.models import Driver
from django.shortcuts import get_object_or_404

@login_required
def add_driver(request):
    if request.user.profile.role != "ADMIN":
        return redirect('home')

    form = DriverCreationForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('add_driver')

    drivers = Driver.objects.all()
    return render(request, 'accounts/add_driver.html', {'form': form, 'drivers': drivers})

@login_required
def delete_driver(request, id):
    driver = get_object_or_404(Driver, id=id)
    user = driver.user
    user.delete() # Profile and Driver should be deleted via CASCADE
    return redirect('add_driver')

@login_required
def edit_driver(request, id):
    driver = get_object_or_404(Driver, id=id)
    # Using a separate form for editing driver details
    from .forms import DriverForm
    form = DriverForm(request.POST or None, instance=driver)
    if form.is_valid():
        form.save()
        return redirect('add_driver')
    
    drivers = Driver.objects.all()
    return render(request, 'accounts/add_driver.html', {
        'form': form, 
        'drivers': drivers,
        'edit_mode': True
    })

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # role-based redirect
            if user.profile.role == "ADMIN":
                return redirect('admin_dashboard')
            elif user.profile.role == "DRIVER":
                return redirect('driver_dashboard')
            elif user.profile.role == "PARENT":
                return redirect('parent_dashboard')
            else:
                return redirect('home')
        else:
            messages.error(request, "Invalid username or password")

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('home')
