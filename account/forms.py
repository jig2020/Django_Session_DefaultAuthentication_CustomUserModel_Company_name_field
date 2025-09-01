from django import forms
from django.contrib.auth.forms import UserCreationForm
from account.models import MyUser
from django.contrib.auth import authenticate

class UserRegistrationForm(UserCreationForm): # inheriting from UserCreationForm to use Django's built-in user creation form functionality but in this case our default user model fields    
    class Meta:
        model = MyUser
        fields = ['email','company_name', 'password1', 'password2'] # adding our custom fields to the form
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if MyUser.objects.filter(email=email).exists():
            raise forms.ValidationError("This email is already registered.")
        #return email
     
class UserLoginForm(forms.ModelForm):  # this is a simple form for user login
    password = forms.CharField(label="password", widget=forms.PasswordInput)  # adding password field with password input type
    
    class Meta:
        model = MyUser
        fields = ['email', 'password'] #the fields we want on the form 
        
    def clean(self):#self here refers to the instance of the form being cleaned, we have to define this clean function to override the default clean function that django has to suit our custom model
        
        if self.is_valid():
            email = self.cleaned_data['email']
            password = self.cleaned_data['password']
            if not authenticate(email=email, password=password):#authenticating the values the users pass into th form which are the email and password
                raise forms.ValidationError("Invalid login credentials") #raise validation error if authentication fails
#authenticate the email and the password we are cheaking thwm againt the authentication function if it matches what we have in the database.