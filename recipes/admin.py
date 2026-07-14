from django.contrib import admin
from .models import Recipe


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('recipe_name', 'category', 'difficulty', 'cooking_time', 'servings', 'created_at')
    list_filter = ('category', 'difficulty', 'created_at')
    search_fields = ('recipe_name', 'ingredients', 'category')
    ordering = ('-created_at',)
    readonly_fields = ('created_at', 'updated_at')

    fieldsets = (
        ('Basic Information', {
            'fields': ('recipe_name', 'recipe_image', 'category', 'description')
        }),
        ('Recipe Details', {
            'fields': ('ingredients', 'steps', 'cooking_time', 'difficulty', 'servings')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',),
        }),
    )
