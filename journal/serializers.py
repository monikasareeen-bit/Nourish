from rest_framework import serializers
from .models import FoodLog, MoodLog, BingeEpisode


class FoodLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = FoodLog
        fields = [
            'id', 'meal_type', 'food_items', 'calories',
            'hunger_level', 'fullness_level',
            'emotion_before', 'emotion_after',
            'notes', 'logged_at'
        ]
        read_only_fields = ['id', 'logged_at']

    def validate_hunger_level(self, value):
        if not 1 <= value <= 10:
            raise serializers.ValidationError("Hunger level must be between 1 and 10.")
        return value

    def validate_fullness_level(self, value):
        if not 1 <= value <= 10:
            raise serializers.ValidationError("Fullness level must be between 1 and 10.")
        return value


class MoodLogSerializer(serializers.ModelSerializer):
    class Meta:
        model = MoodLog
        fields = [
            'id', 'mood', 'stress_level', 'sleep_hours',
            'water_intake_liters', 'exercise_done',
            'notes', 'logged_at'
        ]
        read_only_fields = ['id', 'logged_at']

    def validate_mood(self, value):
        if not 1 <= value <= 10:
            raise serializers.ValidationError("Mood must be between 1 and 10.")
        return value

    def validate_stress_level(self, value):
        if not 1 <= value <= 10:
            raise serializers.ValidationError("Stress level must be between 1 and 10.")
        return value


class BingeEpisodeSerializer(serializers.ModelSerializer):
    class Meta:
        model = BingeEpisode
        fields = [
            'id', 'trigger', 'foods_consumed',
            'duration_minutes', 'emotion_during',
            'coping_strategy_used', 'logged_at'
        ]
        read_only_fields = ['id', 'logged_at']