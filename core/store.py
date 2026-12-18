# Хранилище заявок в оперативной памяти

# «Таблица заявок» — список словарей
# Каждая заявка: {"id", "title", "description", "priority", "status"}
TICKETS = []
NEXT_ID = 1

# Вернуть список всех заявок
def get_all():
    return TICKETS

# Создание заявки
def add(title, description, priority):
    global NEXT_ID
    ticket = {
        "id": NEXT_ID,
        "title": title,
        "description": description,
        "priority": priority,
        "status": "Новая"
    }
    TICKETS.append(ticket)
    NEXT_ID += 1
    return ticket

# Поиск заявки по ID
def get_by_id(ticket_id):
    for t in TICKETS:
        if t["id"] == ticket_id:
            return t
    return None
