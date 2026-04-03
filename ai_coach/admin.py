from django.contrib import admin
from .models import ChatSession, ChatMessage, CopingStrategy, UserCopingLog


class ChatMessageInline(admin.TabularInline):
    model = ChatMessage
    extra = 0
    readonly_fields = ("role", "content", "timestamp")
    can_delete = False
    ordering = ("timestamp",)
    fields = ("role", "content", "timestamp")

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(ChatSession)
class ChatSessionAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "title", "message_count", "created_at", "updated_at")
    list_filter = ("created_at",)
    search_fields = ("user__email", "title")
    ordering = ("-updated_at",)
    readonly_fields = ("created_at", "updated_at")
    inlines = (ChatMessageInline,)

    def message_count(self, obj):
        return obj.messages.count()
    message_count.short_description = "Messages"


@admin.register(ChatMessage)
class ChatMessageAdmin(admin.ModelAdmin):
    list_display = ("id", "session", "role", "short_content", "timestamp")
    list_filter = ("role", "timestamp")
    search_fields = ("session__user__email", "content")
    ordering = ("-timestamp",)
    readonly_fields = ("timestamp",)

    def short_content(self, obj):
        return obj.content[:80] + "..." if len(obj.content) > 80 else obj.content
    short_content.short_description = "Content"


@admin.register(CopingStrategy)
class CopingStrategyAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "duration_minutes", "is_active")
    list_filter = ("category", "is_active")
    search_fields = ("title", "description")
    list_editable = ("is_active",)
    ordering = ("category", "title")
    fields = ("title", "category", "description", "duration_minutes", "is_active")


@admin.register(UserCopingLog)
class UserCopingLogAdmin(admin.ModelAdmin):
    list_display = ("user", "strategy", "helped", "used_at")
    list_filter = ("helped", "used_at", "strategy__category")
    search_fields = ("user__email", "strategy__title")
    ordering = ("-used_at",)
    readonly_fields = ("used_at",)