import datetime
from django.shortcuts import render, redirect, get_object_or_404
from boats.models import Boat
from reviews.forms import ReviewForm, GuestReviewForm
from reviews.views import handle_review_post
from main.utils import build_month_calendar, get_next_month

# Create your views here.


def boat_detail(request, slug):
    boat = get_object_or_404(Boat, slug=slug)

    if request.method == 'POST':
        saved = handle_review_post(request, boat=boat)
        if saved:
            return redirect('boat_detail', slug=slug)
        if request.user.is_authenticated:
            form = ReviewForm(request.POST)
        else:
            form = GuestReviewForm(request.POST)
    else:
        if request.user.is_authenticated:
            form = ReviewForm()
        else:
            form = GuestReviewForm()

    today = datetime.date.today()
    booked_dates = set(boat.booked_dates.values_list('date', flat=True))
    next_year, next_month = get_next_month(today.year, today.month)
    calendars = [
        build_month_calendar(today.year, today.month, booked_dates),
        build_month_calendar(next_year, next_month, booked_dates),
    ]

    return render(request, 'boats/boat_detail.html', {
        'boat': boat,
        'reviews': boat.reviews.all(),
        'form': form,
        'calendars': calendars,
    })
