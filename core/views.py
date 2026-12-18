from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .models import Event, Ticket

MIN_TITLE_LENGTH = 5


def index(request):
    tickets = Ticket.objects.all()
    return render(request, "core/index.html", {
        "total": tickets.count(),
        "new_count": tickets.filter(status="Новая").count(),
        "last_ticket": tickets.first(),
        "last_event": Event.objects.order_by("-created_at").first(),
    })


def ticket_list(request):
    tickets = Ticket.objects.all()
    return render(request, "core/ticket_list.html", {"tickets": tickets})


def ticket_detail(request, ticket_id):
    try:
        ticket = Ticket.objects.get(id=ticket_id)
    except Ticket.DoesNotExist:
        return render(request, "core/error.html", {
            "error_code": "404",
            "error_title": "Заявка не найдена",
            "error_message": f"Заявки с номером {ticket_id} нет в базе.",
        }, status=404)
    return render(request, "core/ticket_detail.html", {
        "ticket": ticket,
        "status_choices": Ticket.STATUS_CHOICES,
    })


def ticket_create(request):
    form_data = {
        "title": "",
        "description": "",
        "priority": "Обычный",
        "category": "Другое",
    }
    error = None

    if request.method == "POST":
        form_data = {
            "title": request.POST.get("title", "").strip(),
            "description": request.POST.get("description", "").strip(),
            "priority": request.POST.get("priority", "Обычный").strip() or "Обычный",
            "category": request.POST.get("category", "Другое").strip() or "Другое",
        }

        if not form_data["title"]:
            error = "Тема не может быть пустой."
        elif len(form_data["title"]) < MIN_TITLE_LENGTH:
            error = f"Тема должна содержать минимум {MIN_TITLE_LENGTH} символов."
        elif form_data["priority"] not in dict(Ticket.PRIORITY_CHOICES):
            error = "Выберите приоритет из списка."
        elif form_data["category"] not in dict(Ticket.CATEGORY_CHOICES):
            error = "Выберите категорию из списка."
        else:
            ticket = Ticket.objects.create(
                title=form_data["title"],
                description=form_data["description"],
                priority=form_data["priority"],
                category=form_data["category"],
            )
            Event.objects.create(
                ticket=ticket,
                message=f"Создана заявка №{ticket.id} «{ticket.title}»",
            )
            return redirect("ticket_list")

    return render(request, "core/ticket_form.html", {
        "error": error,
        "form_data": form_data,
        "category_choices": Ticket.CATEGORY_CHOICES,
    })


def event_list(request):
    events = Event.objects.select_related("ticket").order_by("-created_at")
    return render(request, "core/events.html", {
        "events": events,
        "unread": events.filter(status=Event.STATUS_NEW).count(),
    })


@require_POST
def event_mark_read(request, event_id):
    event = get_object_or_404(Event, id=event_id)
    event.status = Event.STATUS_READ
    event.save(update_fields=["status"])
    return redirect("event_list")


@require_POST
def ticket_set_status(request, ticket_id):
    ticket = get_object_or_404(Ticket, id=ticket_id)
    new_status = request.POST.get("status", "").strip()

    if new_status not in dict(Ticket.STATUS_CHOICES):
        return render(request, "core/error.html", {
            "error_code": "400",
            "error_title": "Недопустимый статус",
            "error_message": f"Статус «{new_status}» не входит в список допустимых.",
        }, status=400)

    ticket.status = new_status
    ticket.save(update_fields=["status"])
    return redirect("ticket_detail", ticket_id=ticket.id)
