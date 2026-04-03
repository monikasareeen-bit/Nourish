from rest_framework import serializers
from .models import ChatSession, ChatMessage, CopingStrategy, UserCopingLog


class ChatMessageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ChatMessage
        fields = ['id', 'role', 'content', 'timestamp']
        read_only_fields = ['id', 'timestamp']


class ChatSessionSerializer(serializers.ModelSerializer):
    messages = ChatMessageSerializer(many=True, read_only=True)

    class Meta:
        model = ChatSession
        fields = ['id', 'title', 'messages', 'created_at', 'updated_at']
        read_only_fields = ['id', 'created_at', 'updated_at']


class CopingStrategySerializer(serializers.ModelSerializer):
    class Meta:
        model = CopingStrategy
        fields = ['id', 'title', 'description', 'category', 'duration_minutes']


class UserCopingLogSerializer(serializers.ModelSerializer):
    strategy = CopingStrategySerializer(read_only=True)
    strategy_id = serializers.PrimaryKeyRelatedField(
        queryset=CopingStrategy.objects.all(),
        source='strategy',
        write_only=True
    )

    class Meta:
        model = UserCopingLog
        fields = ['id', 'strategy', 'strategy_id', 'helped', 'notes', 'used_at']
        read_only_fields = ['id', 'used_at']