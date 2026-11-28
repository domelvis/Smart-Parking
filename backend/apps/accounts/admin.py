from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Company, User


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'is_active', 'created_at')
    search_fields = ('name', 'slug')


@admin.register(User)
class UserAdminPanel(UserAdmin):
    list_display = ('username', 'email', 'company', 'role', 'is_active')
    list_filter = ('role', 'company', 'is_active')
    fieldsets = UserAdmin.fieldsets + (
        ('Smart Parking', {'fields': ('company', 'role', 'phone')}),
    )
