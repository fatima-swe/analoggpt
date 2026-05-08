from django.db import models


class Law(models.Model):
    """Законы КР"""

    CATEGORY_CHOICES = [
        ('criminal', 'Уголовный кодекс'),
        ('civil', 'Гражданский кодекс'),
        ('family', 'Семейный кодекс'),
        ('labor', 'Трудовой кодекс'),
        ('administrative', 'Административный кодекс'),
        ('tax', 'Налоговый кодекс'),
        ('land', 'Земельный кодекс'),
        ('other', 'Другое'),
    ]

    title = models.CharField(max_length=500, verbose_name='Название')
    content = models.TextField(verbose_name='Текст статьи')
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES,
        verbose_name='Категория'
    )
    article_number = models.CharField(
        max_length=50,
        blank=True,
        verbose_name='Номер статьи'
    )
    law_number = models.CharField(
        max_length=100,
        blank=True,
        verbose_name='Номер закона'
    )
    adopted_date = models.DateField(
        null=True,
        blank=True,
        verbose_name='Дата принятия'
    )
    is_active = models.BooleanField(
        default=True,
        verbose_name='Действующий'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Закон'
        verbose_name_plural = 'Законы'
        ordering = ['category', 'article_number']

    def __str__(self):
        return f"{self.get_category_display()} | Ст. {self.article_number} | {self.title}"


class ChatSession(models.Model):
    """Сессия чата юриста"""

    session_id = models.CharField(max_length=100, unique=True)
    user_name = models.CharField(
        max_length=200,
        blank=True,
        verbose_name='Имя юриста'
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = 'Сессия чата'
        verbose_name_plural = 'Сессии чатов'
        ordering = ['-created_at']

    def __str__(self):
        return f"Сессия {self.session_id} — {self.created_at.strftime('%d.%m.%Y %H:%M')}"


class Message(models.Model):
    """Сообщения в чате"""

    ROLE_CHOICES = [
        ('user', 'Юрист'),
        ('assistant', 'ИИ Ассистент'),
    ]

    session = models.ForeignKey(
        ChatSession,
        on_delete=models.CASCADE,
        related_name='messages'
    )
    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        verbose_name='Роль'
    )
    content = models.TextField(verbose_name='Сообщение')
    law_references = models.TextField(
        blank=True,
        verbose_name='Ссылки на законы'  # какие законы использовал ИИ
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Сообщение'
        verbose_name_plural = 'Сообщения'
        ordering = ['created_at']

    def __str__(self):
        return f"{self.get_role_display()}: {self.content[:50]}"