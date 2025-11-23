from django.shortcuts import render, get_object_or_404
from django.http import HttpResponseRedirect, Http404
from django.urls import reverse
from .models import ShortenedURL

def home(request):
    """Home page with URL shortening form"""
    if request.method == 'POST':
        original_url = request.POST.get('original_url')
        if original_url:
            try:
                # Create new shortened URL
                shortened_url = ShortenedURL.objects.create(original_url=original_url)
                
                # Generate the short URL - FIXED: using the correct URL name
                short_url = request.build_absolute_uri(
                    reverse('redirect_to_original', args=[shortened_url.short_code])
                )
                
                # Get recent URLs for display
                recent_urls = ShortenedURL.objects.all().order_by('-created_at')[:10]
                
                return render(request, 'links/home.html', {
                    'short_url': short_url,
                    'original_url': shortened_url.original_url,
                    'recent_urls': recent_urls,
                    'success': True
                })
            except Exception as e:
                # Handle any errors
                recent_urls = ShortenedURL.objects.all().order_by('-created_at')[:10]
                return render(request, 'links/home.html', {
                    'recent_urls': recent_urls,
                    'error': f'Failed to create short URL. Please try again. Error: {str(e)}'
                })
    
    # GET request - show the form
    recent_urls = ShortenedURL.objects.all().order_by('-created_at')[:10]
    return render(request, 'links/home.html', {
        'recent_urls': recent_urls
    })

def redirect_to_original(request, short_code):
    """Redirect to original URL and track clicks"""
    try:
        shortened_url = get_object_or_404(ShortenedURL, short_code=short_code)
        shortened_url.increment_click_count()
        return HttpResponseRedirect(shortened_url.original_url)
    except ShortenedURL.DoesNotExist:
        raise Http404("Short URL not found")