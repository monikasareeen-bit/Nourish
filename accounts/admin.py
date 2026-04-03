from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.html import format_html
from .models import User, Profile


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = "Profile"
    fields = (
        "profile_picture_preview",
        "profile_picture",
        ("age", "gender"),
        ("height_cm", "current_weight_kg", "target_weight_kg"),
        "activity_level",
        "binge_triggers",
    )
    readonly_fields = ("profile_picture_preview",)

    def profile_picture_preview(self, obj):
        if obj.profile_picture:
            return format_html(
                '<img src="{}" style="height:80px; border-radius:50%;" />',
                obj.profile_picture.url,
            )
        return "No picture uploaded"
    profile_picture_preview.short_description = "Current Picture"


@admin.register(User)
class UserAdmin(BaseUserAdmin):
    inlines = (ProfileInline,)
    list_display = ("email", "username", "is_active", "is_staff", "date_joined")
    list_filter = ("is_active", "is_staff", "date_joined")
    search_fields = ("email", "username")
    ordering = ("-date_joined",)
    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2"),
        }),
    )


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "age", "gender", "activity_level", "current_weight_kg", "created_at")
    list_filter = ("gender", "activity_level")
    search_fields = ("user__email", "user__username")
    readonly_fields = ("created_at", "profile_picture_preview")
    fields = (
        "user",
        "profile_picture_preview",
        "profile_picture",
        ("age", "gender"),
        ("height_cm", "current_weight_kg", "target_weight_kg"),
        "activity_level",
        "binge_triggers",
        "created_at",
    )

    def profile_picture_preview(self, obj):
        if obj.profile_picture:
            return format_html(
                '<img src="{}" style="height:80px; border-radius:50%;" />',
                obj.profile_picture.url,
            )
        return "No picture uploaded"
    profile_picture_preview.short_description = "Current Picture"