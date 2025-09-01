from django.contrib import admin
from account.models import MyUser
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin

#customize the admin panel to display the custom user model's fields as we desire
# admin.site.register(MyUser)  # Register the custom user model in the admin site
# This allows you to manage MyUser instances through the Django admin interface.


class MyUserAdmin(BaseUserAdmin):  #list display function to customize the admin panel's display of MyUser instances
    list_display = ('email', 'company_name', 'date_time','last_login', 'is_admin', 'is_active') #frist property we are defining the fields to display in the admin panel
    search_fields = ('email', 'company_name')  #this will allow us to search for users by email and company name
    readonly_fields = ('date_time', 'last_login')  #these fields will be read-only in the admin panel can't be edited by the admin
    list_filter = ('last_login',)
    # fieldsets = (
    #     (None, {'fields': ('email', 'password')}),
    #     ('Personal info', {'fields': ('company_name', 'phone')}),
    #     ('Permissions', {'fields': ('is_admin', 'is_staff', 'is_superuser')}),
    # )
    add_fieldsets = (  #we add user with this function which has tuple of fields
        (None, {
            'classes': ('wide',),#here we are defing the fields that the usercreation form should use tuple
            'fields': ('email', 'company_name', 'phone', 'password1', 'password2')} #here we are telling the user creation form to use this fieldset to  create new users throught the admin panel
        ),
    )
    fieldsets = ()
    ordering = ('email',)  #this will order the users by email in the admin panel
    filter_horizontal = ()
    
admin.site.register(MyUser, MyUserAdmin)  #register the custom user model with the MyUserAdmin class to customize the admin panel's display of MyUser instances 