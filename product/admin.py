from django.contrib import admin
from django.utils.html import format_html
from .models import Category, SubCategory, Product, Slider, Blog, Contactus, Signup


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'slug')
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'slug')
    list_filter = ('category',)
    search_fields = ('name',)
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'name',
        'category',
        'subcategory',
        'image_tag',
        'price',
        'stock',
        'created_at'
    )


    def image_tag(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" />',
                obj.image.url
            )
        return "No Image"

    image_tag.short_description = 'image'


@admin.register(Slider)
class SliderAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'image_tag',
        'created_at'
    )

    def image_tag(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" />',
                obj.image.url
            )
        return "No Image"

    image_tag.short_description = 'Image'


@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = (
        'id',
        'title',
        'image_tag',
        'created_at',
       
        
    )

    def image_tag(self, obj):
        if obj.image:
            return format_html(
                '<img src="{}" width="80" height="80" />',
                obj.image.url
            )
        return "No Image"

    image_tag.short_description = 'Image'


@admin.register(Contactus)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email','phoneno','subject','message','created_at')


@admin.register(Signup)
class SignupAdmin(admin.ModelAdmin):
    list_display = ('fullname','fathername','email','mobile','dob','mothername','gender','address','created_at')




