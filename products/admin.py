from django.contrib import admin
from .models import Product
# Register your models here.
admin.site.register(Product)




# Unregister the Product model if it has been registered already
admin.site.unregister(Product)

# Customizing Product display in the admin page
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'price', 'priority', 'delete_status', 'created_at', 'updated_at')
    list_filter = ('delete_status', 'priority')
    search_fields = ('title', 'description')
    ordering = ('priority',)

# Register the Product model with the custom admin class
admin.site.register(Product, ProductAdmin)
