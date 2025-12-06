from django.shortcuts import render, get_object_or_404
from django.http import Http404
from .models import Article

def archive(request):
    """Отображение всех статей"""
    posts = Article.objects.all()
    return render(request, 'archive.html', {'posts': posts})

def get_article(request, article_id):
    """Отображение одной конкретной статьи"""
    try:
        post = Article.objects.get(id=article_id)
        return render(request, 'article.html', {'post': post})
    except Article.DoesNotExist:
        raise Http404