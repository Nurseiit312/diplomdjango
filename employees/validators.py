import re


def validate_order_number(value):
    if not re.match(r'^[a-zA-Zа-яА-Я0-9\-/]+$', value):
        raise ValueError("Номер приказа может содержать только буквы, цифры, дефис и дробь.")


def validate_cabinet(value):
    if value and len(value) > 10:
        raise ValueError("Номер кабинета не может быть длиннее 10 символов.")
    if value and not re.match(r'^[a-zA-Zа-яА-Я0-9]+$', value):
        raise ValueError("Номер кабинета может содержать только буквы и цифры.")


def validate_dates(start_date, end_date):
    if start_date >= end_date:
        raise ValueError("Дата начала аудита должна быть раньше даты конца. Минимальный срок — 1 день.")