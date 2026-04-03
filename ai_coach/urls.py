from django.urls import path
from .views import (
    ChatSessionListCreateView, ChatView,
    CopingStrategyListView, UserCopingLogListCreateView
)

urlpatterns = [
    path('sessions/', ChatSessionListCreateView.as_view(), name='chat-sessions'),
    path('sessions/<int:session_id>/chat/', ChatView.as_view(), name='chat'),
    path('coping/', CopingStrategyListView.as_view(), name='coping-strategies'),
    path('coping/log/', UserCopingLogListCreateView.as_view(), name='coping-log'),
]