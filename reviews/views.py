from django.contrib import messages
from django.db.models import Avg
from django.shortcuts import render, redirect
from reviews.models import Review
from reviews.forms import ReviewForm, GuestReviewForm

# Create your views here.


def handle_review_post(request, room=None, boat=None):
    """Общая логика сохранения отзыва. Используется на странице отзывов,
    а также на страницах номера и лодки. Возвращает True если отзыв сохранен."""
    if request.user.is_authenticated:
        form = ReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.user = request.user
            review.room = room
            review.boat = boat
            review.save()
            messages.success(request, 'Спасибо, ваш отзыв опубликован')
            return True
    else:
        form = GuestReviewForm(request.POST)
        if form.is_valid():
            review = form.save(commit=False)
            review.room = room
            review.boat = boat
            review.save()
            messages.success(request, 'Спасибо, ваш отзыв опубликован')
            return True
    return False


def review_list(request):
    """Отдельная страница со всеми отзывами по базе и средней оценкой в звездах."""
    if request.method == 'POST':
        handle_review_post(request)
        return redirect('review_list')

    reviews = Review.objects.all()
    average_rating = reviews.aggregate(Avg('rating'))['rating__avg']

    if request.user.is_authenticated:
        form = ReviewForm()
    else:
        form = GuestReviewForm()

    return render(request, 'reviews/review_list.html', {
        'reviews': reviews,
        'average_rating': average_rating,
        'form': form,
    })
