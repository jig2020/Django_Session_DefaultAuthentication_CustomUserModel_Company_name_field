from django.shortcuts import render,redirect
from account.forms import UserRegistrationForm, UserLoginForm
from django.contrib.auth import authenticate, login, logout # Importing necessary functions from Django's auth module


def home_view(request):
    return render(request, 'account/dashboard.html')

def register(request):
    context= {} #context dictionary to hold form data
    if request.POST:
        form= UserRegistrationForm(request.POST)#grabbing the data from the form
        if form.is_valid(): #form data ia valid then save it to the database
            form.save()
            return redirect ('login')#after the user is registered we redirect them to a success page or login page
        context['register_form'] = form #if the form is not valid we will render the form again with the errors
    else:
        form = UserRegistrationForm()#if it is not a get request the user will get the form without any data
        context['register_form'] = form #if the form is not valid we will render the form again with the errors
    return render(request, 'account/register.html', context) #render the register template in passing the context


def login_views(request):
    context={} #context dictionary to hold form data context object
    if request.POST: # Check if the request is a POST request
        form = UserLoginForm(request.POST)  # Grabbing the request data from the form
        
        if form.is_valid():  # If the form data is valid
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            user = authenticate(email=email, password=password) #user object
            
            if user is not None:#if user email and password is correct
                login(request, user)
            return redirect('dashboard') #render the login template
        else:
            context["login_form"]=form #equal to the form we created with the error messages we defined in the clean method
    else:
        form = UserLoginForm()
        context["login_form"]=form
    return render(request, 'account/login.html', context)

def logout_views(request):
    logout(request)
    return redirect('login') #redirect to the login template