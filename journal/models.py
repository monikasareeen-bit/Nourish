from django.db import models
from accounts.models import User

class FoodLog(models.Model):
    MEAL_CHOICES = [
        ('breakfast', 'Breakfast'),
        ('lunch', 'Lunch'),
        ('dinner', 'Dinner'),
        ('snack', 'Snack'),
        ('binge', 'Binge Episode'),  # important for your app
    ]

    EMOTION_CHOICES = [
        ('happy', 'Happy'),
        ('sad', 'Sad'),
        ('anxious', 'Anxious'),
        ('bored', 'Bored'),
        ('stressed', 'Stressed'),
        ('lonely', 'Lonely'),
        ('neutral', 'Neutral'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='food_logs')
    meal_type = models.CharField(max_length=20, choices=MEAL_CHOICES)
    food_items = models.TextField()  # e.g. "2 slices pizza, 1 coke"
    calories = models.PositiveIntegerField(null=True, blank=True)
    hunger_level = models.PositiveSmallIntegerField()  # 1-10 before eating
    fullness_level = models.PositiveSmallIntegerField()  # 1-10 after eating
    emotion_before = models.CharField(max_length=20, choices=EMOTION_CHOICES)
    emotion_after = models.CharField(max_length=20, choices=EMOTION_CHOICES)
    notes = models.TextField(blank=True)
    logged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - {self.meal_type} - {self.logged_at.date()}"


class MoodLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='mood_logs')
    mood = models.PositiveSmallIntegerField()       # 1-10 scale
    stress_level = models.PositiveSmallIntegerField()  # 1-10 scale
    sleep_hours = models.FloatField(null=True, blank=True)
    water_intake_liters = models.FloatField(null=True, blank=True)
    exercise_done = models.BooleanField(default=False)
    notes = models.TextField(blank=True)
    logged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - mood {self.mood} - {self.logged_at.date()}"


class BingeEpisode(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='binge_episodes')
    trigger = models.TextField()           # what caused it
    foods_consumed = models.TextField()    # what they ate
    duration_minutes = models.PositiveIntegerField(null=True, blank=True)
    emotion_during = models.TextField()
    coping_strategy_used = models.TextField(blank=True)  # what helped after
    logged_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} - binge episode - {self.logged_at.date()}"