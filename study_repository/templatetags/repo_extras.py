import os
from django import template

register = template.Library()

ICONS = {
    '.pdf': '\U0001F4D5',    # closed book
    '.doc': '\U0001F4D8', '.docx': '\U0001F4D8',
    '.ppt': '\U0001F4CA', '.pptx': '\U0001F4CA',
    '.xls': '\U0001F4C8', '.xlsx': '\U0001F4C8',
    '.png': '\U0001F5BC', '.jpg': '\U0001F5BC', '.jpeg': '\U0001F5BC', '.gif': '\U0001F5BC',
    '.zip': '\U0001F5C3', '.rar': '\U0001F5C3',
    '.txt': '\U0001F4C4', '.md': '\U0001F4C4',
}
DEFAULT_ICON = '\U0001F4C4'


@register.filter
def file_ext(filename):
    return os.path.splitext(str(filename))[1].lower()


@register.filter
def file_icon(filename):
    ext = file_ext(filename)
    return ICONS.get(ext, DEFAULT_ICON)


@register.filter
def is_pdf(filename):
    return file_ext(filename) == '.pdf'


@register.filter
def filesize(num_bytes):
    """Human readable file size, e.g. 482 KB."""
    try:
        num_bytes = float(num_bytes)
    except (TypeError, ValueError):
        return ""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if num_bytes < 1024:
            return f"{num_bytes:.0f} {unit}" if unit == 'B' else f"{num_bytes:.1f} {unit}"
        num_bytes /= 1024
    return f"{num_bytes:.1f} TB"
