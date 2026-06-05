from django.contrib import admin

from .forms import SiteInfoAdminForm
from .models import Appointment, Doctor, Service, SiteInfo


@admin.register(SiteInfo)
class SiteInfoAdmin(admin.ModelAdmin):
    form = SiteInfoAdminForm
    list_display = ('short_name', 'phone', 'actual_address', 'updated_at')
    fieldsets = (
        ('Основные данные', {
            'fields': ('short_name', 'full_name', 'status_text', 'activity_text', 'director')
        }),
        ('Контакты и режим работы', {
            'fields': ('phone', 'email', 'legal_address', 'actual_address', 'working_hours', 'yandex_map_iframe', 'yandex_reviews_url')
        }),
        ('Регистрационные данные', {
            'fields': ('inn', 'kpp', 'ogrn', 'registered_at', 'authorized_capital', 'business_category')
        }),
        ('Медицинская и правовая информация', {
            'fields': ('license_info', 'license_file', 'appointment_rules', 'paid_services_rules', 'waiting_times', 'accessibility_text', 'supervising_authorities')
        }),
        ('Персональные данные', {
            'fields': ('privacy_policy', 'personal_data_consent')
        }),
    )

    def has_add_permission(self, request):
        if SiteInfo.objects.exists():
            return False
        return super().has_add_permission(request)


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'category', 'order', 'is_active')
    list_editable = ('price', 'order', 'is_active')
    list_filter = ('is_active', 'category')
    search_fields = ('title', 'short_description')
    prepopulated_fields = {'slug': ('title',)}
    ordering = ('order', 'title')


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ('name', 'position', 'schedule', 'order', 'is_active')
    list_editable = ('order', 'is_active')
    list_filter = ('is_active', 'position')
    search_fields = ('name', 'position', 'education', 'certificate')
    ordering = ('order', 'name')


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'phone', 'service', 'preferred_date', 'created_at', 'is_processed', 'consent')
    list_filter = ('service', 'is_processed', 'created_at', 'consent')
    search_fields = ('full_name', 'phone', 'email', 'comment', 'service')
    readonly_fields = ('created_at',)
    list_editable = ('is_processed',)
    ordering = ('-created_at',)
