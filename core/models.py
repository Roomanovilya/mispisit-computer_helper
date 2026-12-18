from django.db import models


class Ticket(models.Model):
    PRIORITY_CHOICES = [
        ("Обычный", "Обычный"),
        ("Высокий", "Высокий"),
        ("Критический", "Критический"),
    ]
    CATEGORY_CHOICES = [
        ("Оборудование", "Оборудование"),
        ("Программное обеспечение", "Программное обеспечение"),
        ("Сеть", "Сеть"),
        ("Другое", "Другое"),
    ]
    STATUS_CHOICES = [
        ("Новая", "Новая"),
        ("В работе", "В работе"),
        ("Решена", "Решена"),
    ]

    title = models.CharField(max_length=200, verbose_name="Тема заявки")
    description = models.TextField(blank=True, verbose_name="Описание")
    priority = models.CharField(
        max_length=50, default="Обычный", choices=PRIORITY_CHOICES,
        verbose_name="Приоритет",
    )
    category = models.CharField(
        max_length=50, default="Другое", choices=CATEGORY_CHOICES,
        verbose_name="Категория",
    )
    status = models.CharField(max_length=50, default="Новая", verbose_name="Статус")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    def __str__(self):
        return self.title

    @property
    def priority_class(self):
        return {
            "Обычный": "text-bg-secondary",
            "Высокий": "text-bg-warning",
            "Критический": "text-bg-danger",
        }.get(self.priority, "text-bg-secondary")

    @property
    def status_class(self):
        return {
            "Новая": "text-bg-primary",
            "В работе": "text-bg-info",
            "Решена": "text-bg-success",
        }.get(self.status, "text-bg-primary")


class Event(models.Model):

    KIND_TICKET_CREATED = "ticket_created"
    KIND_CHOICES = [
        (KIND_TICKET_CREATED, "Заявка создана"),
    ]

    STATUS_NEW = "новое"
    STATUS_READ = "прочитано"
    STATUS_CHOICES = [
        (STATUS_NEW, "новое"),
        (STATUS_READ, "прочитано"),
    ]

    kind = models.CharField(
        max_length=50,
        choices=KIND_CHOICES,
        default=KIND_TICKET_CREATED,
        verbose_name="Событие",
    )
    ticket = models.ForeignKey(
        Ticket,
        on_delete=models.CASCADE,
        related_name="events",
        verbose_name="Заявка",
    )
    message = models.CharField(max_length=255, verbose_name="Сообщение")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default=STATUS_NEW,
        verbose_name="Статус",
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Когда")

    def __str__(self):
        return self.message

    @property
    def is_unread(self):
        return self.status == self.STATUS_NEW

    @property
    def status_class(self):
        return "text-bg-warning" if self.is_unread else "text-bg-secondary"
