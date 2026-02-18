from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
# from .models import CustomUser


# class CustomUserAdmin(UserAdmin):
#     model = CustomUser

#     # ✅ Show these columns on Users list page
#     list_display = ("username", "email", "phone", "role", "is_staff", "is_active")

#     # ✅ Add phone + role in user edit page
#     fieldsets = UserAdmin.fieldsets + (
#         ("Custom Fields", {"fields": ("phone", "role")}),
#     )

#     # ✅ Add phone + role in "Add user" page (create user page)
#     add_fieldsets = UserAdmin.add_fieldsets + (
#         ("Custom Fields", {"fields": ("phone", "role")}),
#     )


# admin.site.register(CustomUser, CustomUserAdmin)




# from django.contrib import admin
# from django.contrib.auth.admin import UserAdmin
# from .models import CustomUser

# admin.site.register(CustomUser, UserAdmin)