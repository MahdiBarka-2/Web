from django.contrib import admin
from .models import Appointment


@admin.action(description='Confirm selected appointments')
def confirm_appointment(model,req,queryset):
    queryset.update(status='Confirmed')

@admin.register(Appointment)
class AppointmentAdminPers(admin.ModelAdmin):
    actions = [confirm_appointment]
    list_display = (
        'id', 'patient', 'doctor', 'appointment_date',
        'reason', 'status', 'duration_minutes',
        'created_at', 'updated_at'
    )

    list_filter = ('status', 'appointment_date', 'doctor', 'patient')
    list_editable = ('status',)
    search_fields = ('patient__username', 'doctor__username', 'reason')
    ordering = ('-appointment_date',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Description', {
            'fields': ('reason', 'prescription', 'status')
        }),
        ('Date and time', {
            'fields': ('appointment_date', 'duration_minutes')
        }),
        ('Doctor / Patient', {
            'fields': ('doctor', 'patient')
        }),
        ('Planification', {
            'fields': ('created_at', 'updated_at')
        }),
    )