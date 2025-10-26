from django.contrib import admin
from .models import Notification

# Register your models here.
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('user','product','title','message','type','sent_at','is_read')
    list_display_links = ('user','product')
    # list_editable = ('')
    search_fields = ('user','product','title','sent_at')
    list_per_page = 25

admin.site.register(Notification, NotificationAdmin)
    # user = models.ForeignKey(User, on_delete=models.CASCADE)
    # product = models.ForeignKey(Product, null=True, on_delete=models.SET_NULL)
    # title = models.CharField(max_length=100)
    # message = models.TextField()
    # type = models.CharField(max_length=50)
    # sent_at = models.DateTimeField(auto_now_add=True)
    # is_read = models.BooleanField(default=False)