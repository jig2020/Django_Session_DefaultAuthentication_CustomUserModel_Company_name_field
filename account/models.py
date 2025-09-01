from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager

#inherits from baseusermanager
class MyUserManager(BaseUserManager): #this is a custom user manager that will be used to create users and superusers
    def create_user(self, email, company_name, phone, password=None):
        if not email: #from here we have validation checks to ensure that the user has provided all necessary information
            raise ValueError("email address is required")
        if not company_name:
            raise ValueError("company name is required")
        if not phone:
            raise ValueError("phone number is required")  #as many fields u provide in ur required fields u should raise an error for it

        user = self.model(
            email=self.normalize_email(email), #normalize_email is a method that will convert the email to lowercase and remove any leading or trailing spaces and also ensures that the email has neccessary format
            company_name=company_name,
            phone=phone
        )
        user.set_password(password)  # set the password using Django's hashing system
        user.save(using=self._db)
        return user
#can be called method or function
    #this function is used to create a superuser, it will be called when we run the command `python manage.py createsuperuser`
    #it will create a user with the is_admin, is_staff and is_superuser fields
    def create_superuser(self, email, company_name, phone, password=None):
        user = self.create_user(email=self.normalize_email(email), company_name=company_name, phone=phone, password=password)  # we are calling the Create_user function to create the user
        user.is_admin = True
        user.is_staff = True
        user.is_superuser = True
        user.save(using=self._db)
        return user
    
    
    
class MyUser(AbstractBaseUser): #we inherit from AbstractBaseUser to use Django's built-in user authentication system like password hashing, session timing and other security features.
# Create your models here.
    email = models.EmailField(verbose_name="email address", unique=True)
    company_name = models.CharField(verbose_name="company name", max_length=100)
    phone = models.CharField(verbose_name="company phone number", max_length=20)
    date_time = models.DateTimeField(verbose_name="date joined", auto_now_add=True)
    last_login = models.DateTimeField(verbose_name="last login", auto_now_add=True)
    #this are boolean fields to determine the user's status yes or no's
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)
    is_superuser = models.BooleanField(default=False)


    USERNAME_FIELD = 'email' #this is the field that most be used to log in the user, in this case, it is the email field
    REQUIRED_FIELDS = ['company_name', 'phone']
    # we have to point the custom user manager to the MyUserManager class so the boject knows the manager we just created
    objects = MyUserManager()
    def __str__(self):
        return self.company_name

    def has_perm(self, perm, obj=None):  # this function is used to get the permission of the user permission functionality
        return True  #the users will have all permissions by default, you can change this to return False if you want to restrict permissions
#here we will be able to define permissions that users will have especially when we create groups
    def has_module_perms(self, perm, obj=None):
        return True  # the users will have all permissions by default, you can change this to return False if you want to restrict permissions

#if the users are going to have access to models