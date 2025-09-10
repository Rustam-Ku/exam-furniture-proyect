from django.contrib import admin

from apps.pages.models import ContactModel,Newsletter,Users_Register,Users_Login

# Register your models here.
admin.site.register(ContactModel)

@admin.register(Newsletter)
class NewsletterAdmin(admin.ModelAdmin):
    list_display = ("email", "subscription_count", "created_at")
    search_fields = ("email",)

@admin.register(Users_Register)
class UserAdmin(admin.ModelAdmin):
    list_display = ("first_name","last_name","email", "password", "created_at")
    search_fields = ("email",)

@admin.register(Users_Login)
class UsersLoginAdmin(admin.ModelAdmin):
    list_display = ("email", "password", "status","active_at")
    search_fields = ("email",)