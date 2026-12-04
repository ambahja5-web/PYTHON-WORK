from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import Work


def home(request):
    return render(request, 'employee/home.html')


def signup(request):
    if request.method == 'POST':
        first_name = request.POST['first_name']
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        confirm_password = request.POST['confirm_password']

        if password != confirm_password:
            return render(request, 'employee/signup.html',
                          {'error': 'Passwords do not match'})

        if User.objects.filter(username=username).exists():
            return render(request, 'employee/signup.html',
                          {'error': 'Username already exists'})

        User.objects.create_user(
            first_name=first_name,
            email=email,
            username=username,
            password=password
        )

        return redirect('login')

    return render(request, 'employee/signup.html')


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect('dashboard')

        return render(request, 'employee/login.html',
                      {'error': 'Invalid username or password'})

    return render(request, 'employee/login.html')


@login_required
def dashboard(request):
    return render(request, 'employee/dashboard.html')


@login_required
def profile(request):
    return render(request, 'employee/profile.html')


@login_required
def edit_profile(request):
    if request.method == 'POST':
        request.user.first_name = request.POST['first_name']
        request.user.email = request.POST['email']
        request.user.save()

        return redirect('profile')

    return render(request, 'employee/edit_profile.html')


@login_required
def add_work(request):
    if request.method == 'POST':
        title = request.POST['title']
        description = request.POST['description']
        date = request.POST['date']
        status = request.POST['status']
        hours_worked = request.POST['hours_worked']

        Work.objects.create(
            user=request.user,
            title=title,
            description=description,
            date=date,
            status=status,
            hours_worked=hours_worked
        )

        return redirect('view_work')

    return render(request, 'employee/work.html')


@login_required
def view_work(request):
    works = Work.objects.filter(user=request.user)

    return render(
        request,
        'employee/view_work.html',
        {'works': works}
    )


@login_required
def edit_work(request, work_id):
    work = get_object_or_404(
        Work,
        id=work_id,
        user=request.user
    )

    if request.method == 'POST':
        work.title = request.POST['title']
        work.description = request.POST['description']
        work.date = request.POST['date']
        work.status = request.POST['status']
        work.hours_worked = request.POST['hours_worked']

        work.save()

        return redirect('view_work')

    return render(
        request,
        'employee/edit_work.html',
        {'work': work}
    )


@login_required
def delete_work(request, work_id):
    work = get_object_or_404(
        Work,
        id=work_id,
        user=request.user
    )

    if request.method == 'POST':
        work.delete()

    return redirect('view_work')


def logout_view(request):
    logout(request)
    return redirect('home')