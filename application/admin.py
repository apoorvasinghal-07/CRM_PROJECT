from django.contrib import admin
from .models import ApplyApplication


@admin.register(ApplyApplication)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ('id', 'full_name', 'phone','company_name','created_at')
    search_fields = ('full_name',)
    


#admin.site.register(ApplyApplication)