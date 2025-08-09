from django.shortcuts import render, redirect
from .forms import *
from django.contrib.auth import login, logout
from django.http import JsonResponse
from django.contrib import messages
from django.urls import reverse


def login_view(request):
    # Initialize empty signup and login forms (these will be filled if POST is sent)
    signup_form = SignUpForm()
    login_form = CustomLoginForm(request, data=request.POST or None)

    # -----------------------------
    # REGISTRATION SECTION
    # -----------------------------
    if request.method == 'POST' and 'submit_reg' in request.POST:
        # Rebuild the form with submitted data
        signup_form = SignUpForm(request.POST)

        if signup_form.is_valid():
            # Save the new user
            signup_form.save()
            username = signup_form.cleaned_data.get('username')

            # If it's an AJAX request, return JSON response
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'status': 'success',
                    'message': f'Account has been registered for {username}. Please log in.',
                    'switch_to_login': True  # Signal frontend to switch to login tab
                })

            # If it's a normal request, show success message and redirect to login
            messages.success(request, f'Account has been registered for {username}. Please log in.')
            return redirect('login')

    # -----------------------------
    # LOGIN SECTION
    # -----------------------------
    elif request.method == 'POST' and 'submit_login' in request.POST:
        # Rebuild the login form with POST data
        login_form = CustomLoginForm(request, data=request.POST)

        if login_form.is_valid():
            # Get the authenticated user and log them in
            user = login_form.get_user()
            login(request, user)
            username = login_form.cleaned_data.get('username')

            # Always set the message, even if AJAX
            messages.success(request, f'Welcome back {username}')

            # If it's an AJAX request, return JSON with redirect info
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({
                    'status': 'success',
                    'redirect_url': reverse('dashboard'),                    
                    'new_tab': True  # Signal frontend to open dashboard in new tab
                })

            # Otherwise, redirect normally with success message
            # messages.success(request, f'Welcome back {username}')
            return redirect('dashboard')

        else:
            # Login form is invalid
            if request.headers.get('x-requested-with') == 'XMLHttpRequest':
                return JsonResponse({'status': 'fail', 'message': 'Invalid credentials'})
            messages.warning(request, "Invalid credentials")
            return redirect('login')

    # -----------------------------
    # AJAX GET request (e.g., to load modal)
    # -----------------------------
    if request.headers.get('x-requested-with') == 'XMLHttpRequest':
        return render(request, 'member/login_modal.html', {
            'signup_form': signup_form,
            'login_form': login_form
        })

    # -----------------------------
    # Fallback: redirect normal GET to index
    # -----------------------------
    return redirect('index')






def logout_view(request):
    if request.user.is_authenticated:
        logout(request)
        messages.success(request, 'You have been logged out!')
        return redirect('index')






# def login_view(request):
#     signup_form = SignUpForm()
#     login_form = CustomLoginForm(request, data=request.POST or None)

#     # REGISTRATION
#     if request.method == 'POST' and 'submit_reg' in request.POST:
#         signup_form = SignUpForm(request.POST)
#         if signup_form.is_valid():
#             signup_form.save()
#             username = signup_form.cleaned_data.get('username')

#             if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#                 return JsonResponse({
#                     'status': 'success',
#                     'message': f'Account has been registered for {username}. Please log in.',
#                     'switch_to_login': True
#                 })
#             messages.success(request, f'Account has been registered for {username}. Please log in.')
#             return redirect('login')

#     # LOGIN
#     elif request.method == 'POST' and 'submit_login' in request.POST:
#         login_form = CustomLoginForm(request, data=request.POST)
#         if login_form.is_valid():
#             user = login_form.get_user()
#             login(request, user)
#             username = login_form.cleaned_data.get('username')

#             if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#                 return JsonResponse({'status': 'success', 'redirect_url': reverse('dashboard'), 'new_tab': True})

#             messages.success(request, f'Welcome back {username}')
#             return redirect('dashboard')

#         else:
#             if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#                 return JsonResponse({'status': 'fail', 'message': 'Invalid credentials'})
#             messages.warning(request, "Invalid credentials")
#             return redirect('login')

#     # AJAX GET request (load modal)
#     if request.headers.get('x-requested-with') == 'XMLHttpRequest':
#         return render(request, 'member/login_modal.html', {
#             'signup_form': signup_form,
#             'login_form': login_form
#         })

#     return redirect('index')

























