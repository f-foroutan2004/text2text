from django import template
from ..models import TextRecord

register = template.Library()


# 1. کوتاه کردن متن
@register.filter
def truncate_chars(value, count):
    return value[:count]


# 2. بزرگ کردن حرف اول هر کلمه
@register.filter
def capitalize_words(value):
    return value.title()


# 3. جایگزینی کلمه
@register.filter
def replace_word(value, args):
    old_word, new_word = args.split("|")
    return value.replace(old_word, new_word)


# 4. شمارش تعداد کلمات
@register.filter
def word_count(value):
    return len(value.split())



@register.simple_tag
def total_texts():
    return TextRecord.objects.count()


@register.inclusion_tag("texttools/latest_texts.html")
def latest_texts():
    texts = TextRecord.objects.all().order_by("-id")[:3]
    return {"latest_texts": texts}