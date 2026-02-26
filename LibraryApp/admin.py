from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import User, Books, Ownership

@admin.register(User)
class UserAdmin(admin.ModelAdmin): # Подключаем модел User к админке
    list_display = ['username', 'email', 'registration_date']
    list_filter = ['registration_date']
    search_fields = ['username', 'email']

@admin.register(Books)
class BooksAdmin(admin.ModelAdmin):# Подключаем модел User к админке
    list_display = ['name', 'ganre', 'author', 'release_date', 'available_copies']
    list_filter = ['name', 'ganre', 'release_date']
    list_editable = ['available_copies']
    search_fields = ['name', 'author']
    
@admin.register(Ownership)
class OwnershipAdmim(admin.ModelAdmin):
    list_display = ['user', 'book', 'start_date', 'end_date']
    list_filter = ['start_date']
    