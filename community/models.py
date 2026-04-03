from django.db import models
from accounts.models import User

class Post(models.Model):
    CATEGORY_CHOICES = [
        ('story', 'My Story'),
        ('advice', 'Seeking Advice'),
        ('win', 'Celebrating a Win'),
        ('struggle', 'Having a Struggle'),
        ('recipe', 'Healthy Recipe'),
        ('motivation', 'Motivation'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='posts')
    title = models.CharField(max_length=255)
    content = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    is_anonymous = models.BooleanField(default=False)  # hide identity
    likes = models.ManyToManyField(User, related_name='liked_posts', blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        author = "Anonymous" if self.is_anonymous else self.user.email
        return f"{author} - {self.title}"

    def total_likes(self):
        return self.likes.count()


class Comment(models.Model):
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()
    is_anonymous = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        author = "Anonymous" if self.is_anonymous else self.user.email
        return f"{author} - comment on {self.post.title}"


class SavedPost(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='saved_posts')
    post = models.ForeignKey(Post, on_delete=models.CASCADE, related_name='saved_by')
    saved_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'post')  # can't save same post twice

    def __str__(self):
        return f"{self.user.email} saved {self.post.title}"