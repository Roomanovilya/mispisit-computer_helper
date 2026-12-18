from django.db import models


class Ticket(models.Model):
    PRIORITY_CHOICES = [
        ("Обычный", "Обычный"),
        ("Высокий", "Высокий"),
        ("Критический", "Критический"),
    ]

    title = models.CharField(max_length=200, verbose_name="Тема заявки")
    description = models.TextField(blank=True, verbose_name="Описание")
    priority = models.CharField(
        max_length=50, default="Обычный", choices=PRIORITY_CHOICES,
        verbose_name="Приоритет",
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
