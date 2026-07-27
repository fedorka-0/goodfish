from django import forms
from reviews.models import Review

RATING_CHOICES = [(5, '5'), (4, '4'), (3, '3'), (2, '2'), (1, '1')]


class ReviewForm(forms.ModelForm):
    """Форма отзыва для зарегистрированного пользователя, можно поставить звезды."""
    rating = forms.ChoiceField(choices=RATING_CHOICES, label='Оценка в звездах', widget=forms.RadioSelect)

    class Meta:
        model = Review
        fields = ['text', 'rating']
        labels = {
            'text': 'Ваш отзыв',
        }
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4}),
        }


class GuestReviewForm(forms.ModelForm):
    """Форма отзыва для гостя без регистрации, звезды поставить нельзя."""

    class Meta:
        model = Review
        fields = ['author_name', 'text']
        labels = {
            'author_name': 'Ваше имя',
            'text': 'Ваш отзыв',
        }
        widgets = {
            'text': forms.Textarea(attrs={'rows': 4}),
        }
