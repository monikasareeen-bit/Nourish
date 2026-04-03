from django.contrib import admin
from django.utils.html import format_html
from .models import Post, Comment, SavedPost


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    readonly_fields = ("user", "content", "is_anonymous", "created_at")
    can_delete = True
    fields = ("user", "content", "is_anonymous", "created_at")

    def has_add_permission(self, request, obj=None):
        return False


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "display_author", "category", "is_anonymous", "total_likes", "comment_count", "created_at")
    list_filter = ("category", "is_anonymous", "created_at")
    search_fields = ("title", "content", "user__email")
    ordering = ("-created_at",)
    readonly_fields = ("created_at", "updated_at", "total_likes")
    inlines = (CommentInline,)
    fields = (
        "user", "title", "content", "category",
        "is_anonymous", "total_likes",
        "created_at", "updated_at",
    )

    def display_author(self, obj):
        if obj.is_anonymous:
            return format_html('<span style="color:#999;">Anonymous</span>')
        return obj.user.email
    display_author.short_description = "Author"

    def comment_count(self, obj):
        return obj.comments.count()
    comment_count.short_description = "Comments"


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("display_author", "post", "short_content", "is_anonymous", "created_at")
    list_filter = ("is_anonymous", "created_at")
    search_fields = ("user__email", "content", "post__title")
    ordering = ("-created_at",)
    readonly_fields = ("created_at",)

    def display_author(self, obj):
        if obj.is_anonymous:
            return format_html('<span style="color:#999;">Anonymous</span>')
        return obj.user.email
    display_author.short_description = "Author"

    def short_content(self, obj):
        return obj.content[:80] + "..." if len(obj.content) > 80 else obj.content
    short_content.short_description = "Content"


@admin.register(SavedPost)
class SavedPostAdmin(admin.ModelAdmin):
    list_display = ("user", "post", "saved_at")
    list_filter = ("saved_at",)
    search_fields = ("user__email", "post__title")
    ordering = ("-saved_at",)
    readonly_fields = ("saved_at",)