import requests
from django.shortcuts import render, redirect
from .models import Hostel
from .forms import HostelForm
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from .models import CustomUser
from django.contrib import messages
from django.shortcuts import render, get_object_or_404, redirect
# from django.contrib.auth.models import User
from .models import Hostel
from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.models import User
from .models import Hostel
from django.shortcuts import render, redirect, get_object_or_404
# from django.contrib.auth.models import User
from .models import Hostel
from django.contrib.auth import get_user_model
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from .models import Hostel, Booking
from .forms import BookingForm
import base64
import datetime


def admin_dashboard(request):
    view_type = request.GET.get('view')

    User = get_user_model()

    users = hostels = None
    if view_type == 'users':
        users = User.objects.all()
    elif view_type == 'hostels':
        hostels = Hostel.objects.all()

    context = {
        'view_type': view_type,
        'users': users,
        'hostels': hostels,
    }
    return render(request, 'admin.html', context)


def hostel_dashboard(request):
    if request.method == 'POST':
        form = HostelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            messages.success(request, 'Hostel added successfully!')
            return redirect('hostel_dashboard')  # reloads the same page
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = HostelForm()

    return render(request, 'addhostel.html', {'form': form})



def student_dashboard(request):
    hostels = Hostel.objects.all()
    return render(request, 'index.html', {'hostels': hostels})

def add_hostel(request):
    if request.method == 'POST':
        form = HostelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = HostelForm()
    return render(request, 'addhostel.html', {'form': form})






def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})


def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        # confirm_password = request.POST['confirm_password']

        # if password != confirm_password:
        #     return render(request, 'login.html', {'error': 'Passwords do not match.'})

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            # Redirect based on user type
            if user.user_type == 'admin':
                return redirect('admin_dashboard')
            elif user.user_type == 'manager':
                return redirect('hostel_dashboard')
            else:
                return redirect('student_dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password.'})

    return render(request, 'login.html')





def edit_user(request, user_id):

    User = get_user_model() 
    user = get_object_or_404(User, id=user_id)
    
    if request.method == 'POST':
        user.username = request.POST.get('username')
        user.email = request.POST.get('email')
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.save()
        return redirect('/Subcontainer/admin-dashboard/?view=users')
    
    return render(request, 'edit_user.html', {'user': user})





def edit_hostel(request, hostel_id):
    hostel = get_object_or_404(Hostel, id=hostel_id)

    if request.method == 'POST':
        hostel.name = request.POST.get('name')
        hostel.location = request.POST.get('location')
        hostel.price = request.POST.get('price')
        hostel.amenities = request.POST.get('amenities')
        hostel.house_type = request.POST.get('house_type')
        if 'image' in request.FILES:
            hostel.image = request.FILES['image']

        hostel.save()
        return redirect('/Subcontainer/admin-dashboard/?view=hostels')

    return render(request, 'edit_hostel.html', {'hostel': hostel})


def delete_user(request, user_id):


    User = get_user_model()  
    user = get_object_or_404(User, id=user_id)

    if request.method == 'POST':
        user.delete()
        return redirect('/Subcontainer/admin-dashboard/?view=users')

    return render(request, 'delete_user.html', {'user': user})



def delete_hostel(request, hostel_id):
    hostel = get_object_or_404(Hostel, id=hostel_id)

    if request.method == 'POST':
        hostel.delete()
        return redirect('/Subcontainer/admin-dashboard/?view=hostels')

    return render(request, 'delete_hostel.html', {'hostel': hostel})



# @login_required
def book_hostel(request, hostel_id):
    hostel = get_object_or_404(Hostel, id=hostel_id)

    if request.method == 'POST':
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save(commit=False)
            booking.user = request.user
            booking.hostel = hostel
            booking.save()

            # Trigger M-Pesa STK push here
            response = send_mpesa_stk_push(booking.phone_number, booking.booking_fee)
            
            return render(request, 'payment_pending.html', {'hostel': hostel, 'response': response})
    else:
        form = BookingForm(initial={'booking_fee': 300})

    return render(request, 'book_hostel.html', {'form': form, 'hostel': hostel})


# --- M-PESA STK PUSH FUNCTION ---
def send_mpesa_stk_push(phone_number, amount):
    # Replace with your Safaricom credentials
    consumer_key = 'x2GdoDLkYDVtnHQyP9B3XIHDKfoCUABzvs31uCZSO4jGM7kx'
    consumer_secret = 'tIKhsq42sI8ghvQBMQeHihdmjSnOqA5gLzFvGqC1GRI8PGoSHj5Dt6QfcuStDQ4S' 
    business_shortcode = '174379'
    passkey = 'bfb279f9aa9bdbcf158e97dd71a467cd2e0c893059b10f78e6b72ada1ed2c919'
    callback_url = 'https://darajambili.herokuapp.com/express-payment'

    # Get access token
    auth_url = 'https://sandbox.safaricom.co.ke/oauth/v1/generate?grant_type=client_credentials'
    response = requests.get(auth_url, auth=(consumer_key, consumer_secret))
    access_token = response.json()['access_token']

    # Create password
    timestamp = datetime.datetime.now().strftime('%Y%m%d%H%M%S')
    password = base64.b64encode((business_shortcode + passkey + timestamp).encode()).decode()

    # STK push payload
    stk_url = 'https://sandbox.safaricom.co.ke/mpesa/stkpush/v1/processrequest'
    headers = {'Authorization': f'Bearer {access_token}'}
    payload = {
        "BusinessShortCode": business_shortcode,
        "Password": password,
        "Timestamp": timestamp,
        "TransactionType": "CustomerPayBillOnline",
        "Amount": int(amount),
        "PartyA": phone_number,
        "PartyB": business_shortcode,
        "PhoneNumber": phone_number,
        "CallBackURL": callback_url,
        "AccountReference": "WemaHostel",
        "TransactionDesc": "Hostel Booking Fee"
    }

    response = requests.post(stk_url, json=payload, headers=headers)
    return response.json()
