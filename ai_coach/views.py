from rest_framework import generics, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.conf import settings
from groq import Groq
from .models import ChatSession, ChatMessage, CopingStrategy, UserCopingLog
from .serializers import (
    ChatSessionSerializer, ChatMessageSerializer,
    CopingStrategySerializer, UserCopingLogSerializer
)

SYSTEM_PROMPT = """You are Nourish Coach, a warm, empathetic AI wellness coach 
specializing in helping people overcome obesity and binge eating disorders. 

Your approach:
- Always be compassionate and non-judgmental
- Never shame or criticize the user about their eating or weight
- Use evidence-based techniques from CBT and mindful eating
- Celebrate small wins enthusiastically
- When a user feels like bingeing, offer immediate coping strategies
- Ask thoughtful questions to understand triggers
- Keep responses concise and actionable

You are NOT a replacement for professional medical or psychological help. 
If someone seems to be in crisis, always encourage them to seek professional support.
"""


class ChatSessionListCreateView(generics.ListCreateAPIView):
    serializer_class = ChatSessionSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ChatSession.objects.filter(user=self.request.user).order_by('-updated_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class ChatView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, session_id):
        user_message = request.data.get('message', '').strip()
        if not user_message:
            return Response(
                {'error': 'Message cannot be empty.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            session = ChatSession.objects.get(id=session_id, user=request.user)
        except ChatSession.DoesNotExist:
            return Response({'error': 'Session not found.'}, status=status.HTTP_404_NOT_FOUND)

        # Save user message
        ChatMessage.objects.create(
            session=session,
            role='user',
            content=user_message
        )

        # Build conversation history for Claude
        history = ChatMessage.objects.filter(session=session).order_by('timestamp')
        messages = [
            {"role": msg.role, "content": msg.content}
            for msg in history
        ]

        # Call Groq API
        try:
            client = Groq(api_key=settings.GROQ_API_KEY)
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[{"role": "system", "content": SYSTEM_PROMPT}] + messages,
                max_tokens=1024
            )
            assistant_reply = response.choices[0].message.content

        except Exception as e:
            return Response(
                {'error': f'AI service error: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )

        # Save assistant reply
        ChatMessage.objects.create(
            session=session,
            role='assistant',
            content=assistant_reply
        )

        # Auto-generate session title from first message
        if not session.title and history.count() <= 2:
            session.title = user_message[:50]
            session.save()

        return Response({
            'message': assistant_reply,
            'session_id': session.id
        })


class CopingStrategyListView(generics.ListAPIView):
    serializer_class = CopingStrategySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = CopingStrategy.objects.filter(is_active=True)
        category = self.request.query_params.get('category')
        if category:
            queryset = queryset.filter(category=category)
        return queryset


class UserCopingLogListCreateView(generics.ListCreateAPIView):
    serializer_class = UserCopingLogSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return UserCopingLog.objects.filter(user=self.request.user).order_by('-used_at')

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)