# users/views.py
from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth import login as django_login, logout as django_logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegisterForm
from .models import User
from django.utils.http import url_has_allowed_host_and_scheme
from django.utils.timezone import now

def signup(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            # Save the user instance, hashing the password
            user = form.save(commit=False)
            user.password = make_password(form.cleaned_data['password'])
            user.save()

            messages.success(request, "Signup successful! Please log in.")
            return redirect('login')
        else:
            messages.error(request, "There was an error with your signup. Please try again.")
    else:
        form = UserRegisterForm()

    return render(request, 'signup.html', {'form': form})


def login_view(request):
    # The page the person wanted before being asked to log in (kept through failed attempts)
    next_url = request.POST.get('next') or request.GET.get('next') or ''
    context = {'next': next_url}

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            return render(request, 'login.html', {**context, 'error': 'Invalid email or password'})

        if check_password(password, user.password):
            # Update the last_login field
            user.last_login = now()
            user.save()

            # Log the user in
            django_login(request, user)

            # Go back to the page they wanted, if it is a page on this site; otherwise the dashboard
            if next_url and url_has_allowed_host_and_scheme(
                next_url, allowed_hosts={request.get_host()}, require_https=request.is_secure()
            ):
                return redirect(next_url)
            return redirect('index')
        else:
            return render(request, 'login.html', {**context, 'error': 'Invalid email or password'})

    return render(request, 'login.html', context)


@login_required
def logout_view(request):
    # Only the Log out button (a POST form with a CSRF token) logs people out.
    # A plain link or another website cannot sign someone out without them asking.
    if request.method != 'POST':
        return redirect('index')
    django_logout(request)
    messages.success(request, "You've been logged out.")
    return redirect('index_before_login')
