# from django.shortcuts import render,redirect
# from django.contrib.auth import authenticate,login,logout
# from django.contrib.auth.models import User
# from django.contrib import messages
# from .models import Customer
# # Create your views here.
# def show_account(request):
#     context={}
#     if request.POST and 'register' in request.POST:
#         context['register'] = True
#         try:
#             username = request.POST.get('username')
#             password = request.POST.get('password')
#             email = request.POST.get('email')
#             address = request.POST.get('address')
#             phone = request.POST.get('phone')
#             # Creates user account
#             user = User.objects.create_user(
#                 username=username,
#                 password=password,
#                 email=email
#             )
#             # Creates customer account
#             customer = Customer.objects.create(
#                 name=username,
#                 user=user,
#                 phone=phone,
#                 address=address
#             )
#             success_message = "User registered successfully!"
#             messages.success(request, success_message)
#             return redirect('account')
#         except Exception as e:
#             error_message = "Duplicate value or invalid input"
#             messages.error(request, error_message)

#     if request.POST and 'login' in request.POST:
#         context['register'] = False
#         username = request.POST.get('username')
#         password = request.POST.get('password')
#         user = authenticate(username=username, password=password)
#         if user:
#             login(request, user)
#             return redirect('index')
#         else:
#             messages.error(request, 'Invalid credentials')

#     return render(request, 'account.html', context)

# def sign_out(request):
#     logout(request)
#     return redirect('index')
# from django.shortcuts import render, redirect
# from django.contrib.auth import authenticate, login, logout
# from django.contrib.auth.models import User
# from django.contrib import messages
# from .models import Customer

# def show_account(request):
#     context = {}

#     # Handle user registration
#     if request.method == 'POST' and 'register' in request.POST:
#         context['register'] = True
#         try:
#             username = request.POST.get('username')
#             password = request.POST.get('password')
#             email = request.POST.get('email')
#             address = request.POST.get('address')
#             phone = request.POST.get('phone')

#             # Check if username or email already exists
#             if User.objects.filter(username=username).exists():
#                 messages.error(request, "Username already taken")
#             elif User.objects.filter(email=email).exists():
#                 messages.error(request, "Email already registered")
#             else:
#                 # Creates user account
#                 user = User.objects.create_user(
#                     username=username,
#                     password=password,
#                     email=email
#                 )

#                 # Creates customer account
#                 customer = Customer.objects.create(
#                     name=username,
#                     user=user,
#                     phone=phone,
#                     address=address
#                 )

#                 messages.success(request, "User registered successfully!")
#                 return redirect('account')

#         except Exception as e:
#             messages.error(request, "An error occurred: " + str(e))

#     # Handle user login
#     if request.method == 'POST' and 'login' in request.POST:
#         context['register'] = False
#         username = request.POST.get('Username')  # Note: Case-sensitive, change 'Username' to match your form
#         password = request.POST.get('password')
#         user = authenticate(request, username=username, password=password)

#         if user is not None:
#             login(request, user)
#             return redirect('home')
#         else:
#             messages.error(request, 'Invalid username or password')

#     return render(request, 'account.html', context)

# def sign_out(request):
#     logout(request)
#     return redirect('home')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .models import Customer

def show_account(request):
    context = {}

    # Handle user registration
    if request.method == 'POST' and 'register' in request.POST:
        context['register'] = True
        try:
            username = request.POST.get('username')
            password = request.POST.get('password')
            email = request.POST.get('email')
            address = request.POST.get('address')
            phone = request.POST.get('phone')

            # Check if username or email already exists
            if User.objects.filter(username=username).exists():
                messages.error(request, "Username already taken")
            elif User.objects.filter(email=email).exists():
                messages.error(request, "Email already registered")
            else:
                # Create user account
                user = User.objects.create_user(
                    username=username,
                    password=password,
                    email=email
                )

                # Create customer profile associated with the user
                customer_profile = Customer.objects.create(
                    name=username,
                    user=user,
                    phone=phone,
                    address=address
                )

                messages.success(request, "User registered successfully!")
                return redirect('account')

        except Exception as e:
            messages.error(request, "An error occurred: " + str(e))

    # Handle user login
    if request.method == 'POST' and 'login' in request.POST:
        context['register'] = False
        username = request.POST.get('Username')  # Ensure this matches your form's input name
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'account.html', context)

def sign_out(request):
    logout(request)
    return redirect('home')
