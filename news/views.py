from django.shortcuts import render, redirect
from django.core.paginator import Paginator
from django.contrib import messages
from django.db import transaction
from django.utils import timezone

from .models import News
from .forms import NewsForm, NewsImageFormSet

ALLOWED_PAGE_SIZES = [10, 20, 50]

def news_feed(request):
    # Per-page handling via query param; default 10
    try:
        per_page = int(request.GET.get('per_page', 10))
    except ValueError:
        per_page = 10
    if per_page not in ALLOWED_PAGE_SIZES:
        per_page = 10

    # Handle creation form submit (POST)
    if request.method == 'POST':
        form = NewsForm(request.POST)
        formset = NewsImageFormSet(request.POST, request.FILES, prefix='images')
        if form.is_valid() and formset.is_valid():
            with transaction.atomic():
                news = form.save()
                formset.instance = news
                formset.save()
            messages.success(request, 'News item created successfully.')
            # Redirect to clean the POST and preserve chosen per_page
            return redirect(f'/?per_page={per_page}')
        else:
            messages.error(request, 'Please fix the errors in the form below.')
    else:
        # Pre-fill published_at with "now" for convenience
        form = NewsForm(initial={'published_at': timezone.localtime().strftime('%Y-%m-%dT%H:%M')})
        formset = NewsImageFormSet(prefix='images')

    # Query & paginate
    qs = News.objects.prefetch_related('images').all()
    paginator = Paginator(qs, per_page)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'form': form,
        'formset': formset,
        'page_obj': page_obj,
        'per_page': per_page,
        'allowed_page_sizes': ALLOWED_PAGE_SIZES,
    }
    return render(request, 'news/feed.html', context)
