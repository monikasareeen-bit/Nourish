from django.db import models
from accounts.models import User

class ChatSession(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='chat_sessions')
    title = models.CharField(max_length=255, blank=True)  # auto-generated summary
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.email} - session {self.id}"


class ChatMessage(models.Model):
    ROLE_CHOICES = [
        ('user', 'User'),
        ('assistant', 'Assistant'),  # Claude
    ]

    session = models.ForeignKey(ChatSession, on_delete=models.CASCADE, related_name='messages')
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']  # always in chronological order

    def __str__(self):
        return f"{self.role} - session {self.session.id}"


class CopingStrategy(models.Model):
    CATEGORY_CHOICES = [
        ('breathing', 'Breathing Exercise'),
        ('distraction', 'Distraction Technique'),
        ('journaling', 'Journaling Prompt'),
        ('affirmation', 'Positive Affirmation'),
        ('movement', 'Physical Movement'),
    ]

    title = models.CharField(max_length=255)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    duration_minutes = models.PositiveIntegerField(null=True, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.category} - {self.title}"


class UserCopingLog(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='coping_logs')
    strategy = models.ForeignKey(CopingStrategy, on_delete=models.CASCADE)
    helped = models.BooleanField(null=True, blank=True)  # did it help?
    notes = models.TextField(blank=True)
    used_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.email} used {self.strategy.title}"