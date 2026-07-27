import random
from django.contrib import messages
from django.contrib.auth import login
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import get_user_model
from accounts.forms import RegistrationForm, ConfirmCodeForm, ProfileForm
from accounts.models import Profile, PhoneCode

# Create your views here.

User = get_user_model()


def send_phone_code(user):
    """Генерирует случайный код и 'отправляет' его на телефон.
    Пока в проекте нет настоящего смс шлюза, поэтому код просто выводится
    в консоль сервера. В боевом проекте здесь будет вызов смс сервиса."""
    code = str(random.randint(1000, 9999))
    PhoneCode.objects.create(user=user, code=code)
    print(f'Код подтверждения для пользователя {user.username}: {code}')
    return code


def registration(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.is_active = False
            user.save()
            Profile.objects.create(user=user, phone=form.cleaned_data['phone'])
            send_phone_code(user)
            request.session['pending_user_id'] = user.id
            return redirect('confirm_code')
    else:
        form = RegistrationForm()
    return render(request, 'accounts/registration.html', {'form': form})


def confirm_code(request):
    pending_user_id = request.session.get('pending_user_id')
    if not pending_user_id:
        return redirect('registration')
    user = get_object_or_404(User, id=pending_user_id)

    if request.method == 'POST':
        form = ConfirmCodeForm(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']
            phone_code = user.phone_codes.filter(code=code, is_used=False).first()
            if phone_code:
                phone_code.is_used = True
                phone_code.save()
                user.is_active = True
                user.save()
                del request.session['pending_user_id']
                login(request, user)
                messages.success(request, 'Регистрация завершена, добро пожаловать')
                return redirect('home')
            else:
                messages.error(request, 'Неверный код подтверждения')
    else:
        form = ConfirmCodeForm()
    return render(request, 'accounts/confirm_code.html', {'form': form})


def resend_code(request):
    pending_user_id = request.session.get('pending_user_id')
    if pending_user_id:
        user = get_object_or_404(User, id=pending_user_id)
        send_phone_code(user)
        messages.success(request, 'Код отправлен повторно')
    return redirect('confirm_code')


def profile(request):
    user_profile, created = Profile.objects.get_or_create(user=request.user)
    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=user_profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Данные профиля сохранены')
            return redirect('profile')
    else:
        form = ProfileForm(instance=user_profile)
    return render(request, 'accounts/profile.html', {'form': form})
