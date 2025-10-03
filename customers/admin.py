from django.contrib import admin
from .models import Customer
# Register your models here.
# admin.site.register(Customer)





from django.contrib import admin
from .models import Customer

class CustomerAdmin(admin.ModelAdmin):
    list_display = ('name', 'user', 'email', 'phone', 'address', 'delete_status', 'created_at')
    list_filter = ('delete_status', 'created_at')
    search_fields = ('name', 'user__username', 'user__email', 'phone')
    ordering = ('created_at',)

    def email(self, obj):
        return obj.user.email
    email.short_description = 'Email'

# Ensure this is the only registration
admin.site.register(Customer, CustomerAdmin)
