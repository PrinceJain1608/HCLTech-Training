from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import UserRecord

def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        
        try:
            user = UserRecord.objects.get(email=email)
            if user.check_password(password):
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('student')
            else:
                context = {
                    'error': 'Incorrect password. Please try again.'
                }
                return render(request, 'login.html', context)
        except UserRecord.DoesNotExist:
            context = {
                'error': 'Email not found. Please register first.'
            }
            return render(request, 'login.html', context)
    
    return render(request, 'login.html')


def register_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        username = request.POST.get('username')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        
        # Validation
        if not all([email, username, password, confirm_password]):
            context = {
                'error': 'Please fill all fields'
            }
            return render(request, 'register.html', context)
        
        if password != confirm_password:
            context = {
                'error': 'Passwords do not match'
            }
            return render(request, 'register.html', context)
        
        if len(password) < 6:
            context = {
                'error': 'Password must be at least 6 characters long'
            }
            return render(request, 'register.html', context)
        
        # Check if email already exists
        if UserRecord.objects.filter(email=email).exists():
            context = {
                'error': 'Email already registered. Please login or use a different email.'
            }
            return render(request, 'register.html', context)
        
        # Check if username already exists
        if UserRecord.objects.filter(username=username).exists():
            context = {
                'error': 'Username already taken. Please choose a different username.'
            }
            return render(request, 'register.html', context)
        
        # Create new user
        user = UserRecord(email=email, username=username)
        user.set_password(password)
        user.save()
        
        context = {
            'success': 'Registration successful! Please login with your credentials.'
        }
        return render(request, 'register.html', context)
    
    return render(request, 'register.html')


def table_view(request):
    records = UserRecord.objects.all()[:5]
    context = {
        'records': records
    }
    return render(request, 'table.html', context)


def logout_view(request):
    if 'user_id' in request.session:
        del request.session['user_id']
    if 'username' in request.session:
        del request.session['username']
    return redirect('login')
