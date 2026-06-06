from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import Doctor, Department, Patient, Appointment

def home(request):
    # 1. Handle the Form Submission
    if request.method == 'POST':
        # Security check: Ensure the user is logged in before booking
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to book an appointment.')
            return redirect('login')

        doctor_id = request.POST.get('doctor')
        date = request.POST.get('date')
        time = request.POST.get('time') 
        
        try:
            # Grab the specific patient profile connected to the logged-in user
            patient = Patient.objects.get(user=request.user)
            doctor = Doctor.objects.get(id=doctor_id)
            
            # Save to MySQL under THEIR name
            Appointment.objects.create(
                patient=patient,
                doctor=doctor,
                date=date,
                time=time
            )
            messages.success(request, 'Your appointment was successfully booked!')
        except Patient.DoesNotExist:
            # Prevents an error if a Staff/Admin tries to book an appointment
            messages.error(request, 'System Error: Only registered patient accounts can book appointments.')
            
        return redirect('home')
            
    # 2. Load the Page Normally
    departments = Department.objects.all()
    doctors = Doctor.objects.all()
    
    context = {
        'departments': departments,
        'doctors': doctors,
    }
    return render(request, 'hospital/index.html', context)

# --- AUTHENTICATION VIEWS ---

def register_user(request):
    if request.method == 'POST':
        # 1. Grab data from the frontend form
        username = request.POST.get('username')
        password = request.POST.get('password')
        first_name = request.POST.get('first_name')
        phone = request.POST.get('phone')
        blood_group = request.POST.get('blood_group')

        # 2. Check if username is already taken
        if User.objects.filter(username=username).exists():
            messages.error(request, 'That username is already taken. Please choose another.')
            return redirect('register')

        # 3. Create the Django User (handles password hashing securely)
        user = User.objects.create_user(username=username, password=password, first_name=first_name)
        
        # 4. Create the linked Patient profile
        Patient.objects.create(user=user, phone=phone, blood_group=blood_group, address="Not provided yet")
        
        # 5. Log the user in automatically and redirect to the booking page
        login(request, user)
        messages.success(request, f'Welcome to MediSync, {first_name}!')
        return redirect('home')
        
    return render(request, 'hospital/register.html')

def login_user(request):
    if request.method == 'POST':
        u = request.POST.get('username')
        p = request.POST.get('password')
        
        # Authenticate checks if the username and password match the database
        user = authenticate(request, username=u, password=p)
        
        if user is not None:
            login(request, user)
            messages.success(request, 'You have successfully logged in.')
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password.')
            return redirect('login')
            
    return render(request, 'hospital/login.html')

def logout_user(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('home')