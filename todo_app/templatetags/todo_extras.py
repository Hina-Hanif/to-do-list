from django import template

register = template.Library()

@register.filter
def abs_value(value):
    """Return the absolute value of a number."""
    try:
        return abs(value)
    except (TypeError, ValueError):
        return value

@register.filter
def days_until_due(todo):
    """Calculate days until due date."""
    if todo.due_date and not todo.is_completed:
        from django.utils import timezone
        delta = todo.due_date - timezone.now()
        return delta.days
    return None

@register.filter
def is_overdue(todo):
    """Check if todo is overdue."""
    if todo.due_date and not todo.is_completed:
        from django.utils import timezone
        return timezone.now() > todo.due_date
    return False 