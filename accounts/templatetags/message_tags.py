from django import template

register = template.Library()

@register.filter
def message_icon(tag):
    """Return appropriate Bootstrap icon for message tag"""
    icons = {
        'success': 'check-circle',
        'error': 'exclamation-triangle',
        'danger': 'exclamation-triangle', 
        'warning': 'exclamation-triangle',
        'info': 'info-circle',
    }
    return icons.get(tag, 'info-circle')
