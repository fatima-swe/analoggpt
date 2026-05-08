from django.contrib import admin
from .models import Law, ChatSession, Message

@admin.register(Law)
class LawAdmin(admin.ModelAdmin):
    list_display = ['article_number', 'title', 'category', 'is_active', 'adopted_date']
    list_filter = ['category', 'is_active']
    search_fields = ['title', 'content', 'article_number']
    list_editable = ['is_active']

@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = ['session_id', 'user_name', 'created_at']
    search_fields = ['user_name', 'session_id']

@admin.register(Message)
class MessageAdmin(admin.ModelAdmin):
    list_display = ['session', 'role', 'content', 'created_at']
    list_filter = ['role']
    search_fields = ['content']