# from django.contrib import admin
# from orders.models import Order,OrderedItem
# # Register your models here.
# class OrderAdmin(admin.ModelAdmin):
#     list_display = ("owner", "total_price",)
#     list_filter = [
#         "owner",
#         "order_status",
#     ]
    
#     search_fields = (
#         "owner",
#         "id",
#     )
    
# admin.site.register(Order,OrderAdmin)
from django.contrib import admin
from .models import Order, OrderedItem

class OrderedItemInline(admin.TabularInline):
    model = OrderedItem
    extra = 0
    readonly_fields = ('product', 'quantity')
    can_delete = False
    show_change_link = False

class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'owner', 'order_status', 'total_price', 'delete_status', 'created_at', 'updated_at')
    list_filter = ('order_status', 'delete_status', 'created_at')
    search_fields = ('owner__name', 'id')
    inlines = [OrderedItemInline]
    readonly_fields = ('owner', 'total_price', 'delete_status', 'created_at', 'updated_at')

    # def has_add_permission(self, request):
    #     return False

    # def has_delete_permission(self, request, obj=None):
    #     return False

    def has_change_permission(self, request, obj=None):
        return True

admin.site.register(Order, OrderAdmin)