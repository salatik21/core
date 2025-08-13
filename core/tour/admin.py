from django.contrib import admin
from .models import Category, Photo, ExtraPhoto
admin.site.register(Category)
admin.site.register(Photo)
admin.site.register(ExtraPhoto)

class ExtraRhotoline(admin.TabularInline):
    model = ExtraPhoto
    extra = 1


class PhotoAdmin(admin.ModelAdmin):
    inlines = (ExtraRhotoline)
    list_display = ['title',
                    'category',
                    'author',
                    'date']