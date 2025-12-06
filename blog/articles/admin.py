from django.contrib import admin
from .models import Article

class ArticleAdmin(admin.ModelAdmin):
    # Поля, которые отображаются в списке статей
    list_display = ('title', 'author', 'get_excerpt', 'created_date')
    # Поля для поиска
    search_fields = ('title', 'author__username', 'text')
    # Фильтры справа
    list_filter = ('created_date', 'author')
    # Поля только для чтения
    readonly_fields = ('created_date',)
    # Группировка полей при редактировании
    fieldsets = (
        ('Основная информация', {
            'fields': ('title', 'author')
        }),
        ('Содержание', {
            'fields': ('text',)
        }),
        ('Дополнительно', {
            'fields': ('created_date',),
            'classes': ('collapse',)  # сворачиваемый блок
        }),
    )

admin.site.register(Article, ArticleAdmin)