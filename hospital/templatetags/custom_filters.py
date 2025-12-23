from django import template

register = template.Library()

@register.filter
def add(value, arg):
    """Adds two numbers."""
    return value + arg

@register.filter
def dictfilter(dictionary, key):
    """Fetch a value from a dictionary using a key."""
    return dictionary.get(key, "")

@register.filter
def get_item(dictionary, key):
    """ Custom filter to get a value from a dictionary using a key """
    return dictionary.get(key, None)