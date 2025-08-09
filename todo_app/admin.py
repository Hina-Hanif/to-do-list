from django.contrib import admin
from .models import Todo


@admin.register(Todo)
class TodoAdmin(admin.ModelAdmin):
    list_display = ['title', 'user', 'priority', 'status', 'is_completed', 'created_date', 'due_date']
    list_filter = ['priority', 'status', 'is_completed', 'created_date', 'due_date']
    search_fields = ['title', 'description', 'user__username']
    list_editable = ['priority', 'status', 'is_completed']
    date_hierarchy = 'created_date'
    
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'description', 'user')
        }),
        ('Status & Priority', {
            'fields': ('priority', 'status', 'is_completed')
        }),
        ('Dates', {
            'fields': ('created_date', 'due_date', 'completed_date')
        }),
    )
    
    readonly_fields = ['created_date', 'completed_date'] 