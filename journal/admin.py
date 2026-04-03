from django.contrib import admin
from .models import FoodLog, MoodLog, BingeEpisode


@admin.register(FoodLog)
class FoodLogAdmin(admin.ModelAdmin):
    list_display = ("user", "meal_type", "emotion_before", "emotion_after", "hunger_level", "fullness_level", "logged_at")
    list_filter = ("meal_type", "emotion_before", "emotion_after", "logged_at")
    search_fields = ("user__email", "food_items", "notes")
    ordering = ("-logged_at",)
    readonly_fields = ("logged_at",)
    fieldsets = (
        ("Who & When", {
            "fields": ("user", "logged_at")
        }),
        ("Meal Details", {
            "fields": ("meal_type", "food_items", "calories")
        }),
        ("Hunger & Fullness", {
            "fields": (("hunger_level", "fullness_level"),)
        }),
        ("Emotional State", {
            "fields": (("emotion_before", "emotion_after"),)
        }),
        ("Notes", {
            "fields": ("notes",)
        }),
    )


@admin.register(MoodLog)
class MoodLogAdmin(admin.ModelAdmin):
    list_display = ("user", "mood", "stress_level", "sleep_hours", "exercise_done", "logged_at")
    list_filter = ("exercise_done", "logged_at")
    search_fields = ("user__email", "notes")
    ordering = ("-logged_at",)
    readonly_fields = ("logged_at",)
    fieldsets = (
        ("Who & When", {
            "fields": ("user", "logged_at")
        }),
        ("Wellbeing Scores", {
            "fields": (("mood", "stress_level"),)
        }),
        ("Lifestyle", {
            "fields": ("sleep_hours", "water_intake_liters", "exercise_done")
        }),
        ("Notes", {
            "fields": ("notes",)
        }),
    )


@admin.register(BingeEpisode)
class BingeEpisodeAdmin(admin.ModelAdmin):
    list_display = ("user", "short_trigger", "duration_minutes", "logged_at")
    list_filter = ("logged_at",)
    search_fields = ("user__email", "trigger", "foods_consumed")
    ordering = ("-logged_at",)
    readonly_fields = ("logged_at",)
    fieldsets = (
        ("Who & When", {
            "fields": ("user", "logged_at")
        }),
        ("Episode Details", {
            "fields": ("trigger", "foods_consumed", "duration_minutes")
        }),
        ("Emotional & Recovery", {
            "fields": ("emotion_during", "coping_strategy_used")
        }),
    )

    def short_trigger(self, obj):
        return obj.trigger[:60] + "..." if len(obj.trigger) > 60 else obj.trigger
    short_trigger.short_description = "Trigger"