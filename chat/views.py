from django.shortcuts import render

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from .models import ChatSession, Message
from .ai_service import get_ai_response
import json
import uuid


@csrf_exempt
def chat(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '')
        session_id = data.get('session_id', str(uuid.uuid4()))

        # Получаем или создаём сессию
        session, created = ChatSession.objects.get_or_create(session_id=session_id)

        # Сохраняем вопрос пользователя
        Message.objects.create(
            session=session,
            role='user',
            content=user_message
        )

        # Получаем ответ от AI
        ai_response = get_ai_response(user_message)

        # Сохраняем ответ AI
        Message.objects.create(
            session=session,
            role='assistant',
            content=ai_response
        )

        return JsonResponse({
            'response': ai_response,
            'session_id': session_id
        })

    return JsonResponse({'error': 'Только POST запросы'}, status=400)
