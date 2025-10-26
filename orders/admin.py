from django.contrib import admin
from .models import Order, Orderitem

# Register your models here.

class OrderAdmin(admin.ModelAdmin):
    list_display = ('user','store','total_amount','status','order_date')
    list_display_links = ('user','store')
    # list_editable = ('status',)
    search_fields = ('user','store','status','order_date')
    list_per_page = 25    
    # user= models.ForeignKey(User, on_delete=models.CASCADE, default=1)
    # store= models.ForeignKey(Store, null=True, on_delete=models.SET_NULL)
    # total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    # status = models.CharField(max_length=20, default='pending')
    # order_date = models.DateTimeField(auto_now_add=True)


class OrderitemAdmin(admin.ModelAdmin):
    list_display = ('order','product','quantity','price_at_order')
    list_display_links = ('order','product')
    # list_editable = ('quantity',)
    search_fields = ('order','product')
    list_per_page = 25     


    # order= models.ForeignKey(Order, on_delete=models.CASCADE)
    # product= models.ForeignKey(Product, null=True, on_delete=models.SET_NULL)
    # quantity = models.PositiveIntegerField(default=1)
    # price_at_order= models.DecimalField(max_digits=10, decimal_places=2)

admin.site.register(Order, OrderAdmin)
admin.site.register(Orderitem, OrderitemAdmin)