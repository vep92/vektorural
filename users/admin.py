from django.contrib import admin
from .models import CompanyProfile


@admin.register(CompanyProfile)
class CompanyProfileAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'inn', 'phone', 'user', 'is_verified', 'created_at']
    list_editable = ['is_verified']
    list_filter = ['is_verified']
    search_fields = ['company_name', 'inn', 'phone']
    actions = ['verify_companies']

    def verify_companies(self, request, queryset):
        queryset.update(is_verified=True)
    verify_companies.short_description = 'Подтвердить выбранные компании'