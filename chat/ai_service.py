import cohere
import os
from .models import Law


def get_ai_response(user_question, chat_history=[]):
    """Отвечает на вопрос юриста по законам КР"""

    # Подключаемся к Cohere
    co = cohere.Client(os.getenv('COHERE_API_KEY'))

    # Ищем relevant законы из базы
    laws = Law.objects.all()[:5]  # пока берём первые 5, потом улучшим

    laws_context = ""
    for law in laws:
        laws_context += f"\n{law.title}:\n{law.content}\n"

    # Формируем системный промпт
    system_prompt = f"""Ты юридический ассистент по законам Кыргызской Республики.
Отвечай ТОЛЬКО на основе законов КР которые указаны ниже.
Если ответа нет в законах — так и скажи: "В предоставленных законах КР нет информации по этому вопросу."
Всегда указывай название закона и номер статьи откуда взял ответ.
Отвечай на русском языке.

ЗАКОНЫ КР:
{laws_context}
"""

    # Отправляем запрос
    response = co.chat(
        message=user_question,
        preamble=system_prompt,
        model="command-r-plus-08-2024",
    )

    return response.text