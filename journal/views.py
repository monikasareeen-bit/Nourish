from rest_framework import status, generics
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from .models import FoodLog, MoodLog, BingeEpisode
from .serializers import FoodLogSerializer, MoodLogSerializer, BingeEpisodeSerializer


# ── Food Log Views ────────────────────────────────────
class FoodLogListCreateView(generics.ListCreateAPIView):
    serializer_class = FoodLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FoodLog.objects.filter(user=self.request.user).order_by('-logged_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class FoodLogDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = FoodLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return FoodLog.objects.filter(user=self.request.user)


# ── Mood Log Views ────────────────────────────────────
class MoodLogListCreateView(generics.ListCreateAPIView):
    serializer_class = MoodLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MoodLog.objects.filter(user=self.request.user).order_by('-logged_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class MoodLogDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = MoodLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return MoodLog.objects.filter(user=self.request.user)


# ── Binge Episode Views ───────────────────────────────
class BingeEpisodeListCreateView(generics.ListCreateAPIView):
    serializer_class = BingeEpisodeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BingeEpisode.objects.filter(user=self.request.user).order_by('-logged_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class BingeEpisodeDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BingeEpisodeSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return BingeEpisode.objects.filter(user=self.request.user)


# ── Today's Summary ───────────────────────────────────
class TodaySummaryView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        from django.utils import timezone
        today = timezone.now().date()

        food_logs = FoodLog.objects.filter(
            user=request.user,
            logged_at__date=today
        )
        mood_logs = MoodLog.objects.filter(
            user=request.user,
            logged_at__date=today
        )
        binge_episodes = BingeEpisode.objects.filter(
            user=request.user,
            logged_at__date=today
        )

        total_calories = sum(f.calories or 0 for f in food_logs)
        avg_mood = round(sum(m.mood for m in mood_logs) / len(mood_logs), 1) if mood_logs else None

        return Response({
            'date': today,
            'total_calories': total_calories,
            'food_logs_count': food_logs.count(),
            'avg_mood': avg_mood,
            'binge_episodes_count': binge_episodes.count(),
            'food_logs': FoodLogSerializer(food_logs, many=True).data,
            'mood_logs': MoodLogSerializer(mood_logs, many=True).data,
        })