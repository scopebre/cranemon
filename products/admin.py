from django.contrib import admin
from .models import Product

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    ### angela : add created_at ###
    list_display = ('sku','name','description','price','stock','category','is_active','tag','brand')
    list_display_links = ('sku','name')
    list_editable = ('price','stock','category','is_active')
    search_fields = ('sku','name','category','is_active','tag','brand')
    list_per_page = 25

admin.site.register(Product, ProductAdmin)


    # sku = models.TextField(max_length=20)
    # name = models.CharField(max_length=100)
    # description = models.TextField(max_length=1000)
    # price = models.DecimalField(max_digits=10, decimal_places=2, choices=price_choices.items())
    # stock = models.IntegerField(default=10)
    # category = models.ForeignKey(Category, on_delete=models.CASCADE)
    # is_active=models.BooleanField(default=True)
    # ### angela: created_at = datetime ###
    # tag = models.CharField(choices=TAG, max_length=20)
    # brand = models.CharField(max_length=20, choices=brand_choices.items())
    # product_img = models.ImageField(upload_to='photos/%Y/%m/%d/')
    # product_img1 = models.ImageField(upload_to='photos/%Y/%m/%d/')
    # product_img2 = models.ImageField(upload_to='photos/%Y/%m/%d/')