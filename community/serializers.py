from rest_framework import serializers
from .models import Post, Comment, SavedPost
from accounts.models import User


class CommentSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = ['id', 'author', 'content', 'is_anonymous', 'created_at']
        read_only_fields = ['id', 'created_at']

    def get_author(self, obj):
        if obj.is_anonymous:
            return "Anonymous"
        return obj.user.username


class PostSerializer(serializers.ModelSerializer):
    author = serializers.SerializerMethodField()
    comments = CommentSerializer(many=True, read_only=True)
    total_likes = serializers.SerializerMethodField()
    is_liked = serializers.SerializerMethodField()

    class Meta:
        model = Post
        fields = [
            'id', 'author', 'title', 'content', 'category',
            'is_anonymous', 'total_likes', 'is_liked',
            'comments', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_author(self, obj):
        if obj.is_anonymous:
            return "Anonymous"
        return obj.user.username

    def get_total_likes(self, obj):
        return obj.likes.count()

    def get_is_liked(self, obj):
        request = self.context.get('request')
        if request and request.user.is_authenticated:
            return obj.likes.filter(id=request.user.id).exists()
        return False


class SavedPostSerializer(serializers.ModelSerializer):
    post = PostSerializer(read_only=True)

    class Meta:
        model = SavedPost
        fields = ['id', 'post', 'saved_at']
        read_only_fields = ['id', 'saved_at']