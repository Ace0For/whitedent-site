from django.contrib import messages
from django.shortcuts import redirect, render

from .forms import AppointmentForm
from .models import Doctor, Service, SiteInfo


def get_common_context():
    site_info = SiteInfo.current()
    return {
        'site_info': site_info,
        'clinic_phone': site_info.phone,
        'clinic_address': site_info.actual_address,
        'services': Service.objects.filter(is_active=True).order_by('order', 'title'),
        'doctors': Doctor.objects.filter(is_active=True).order_by('order', 'name'),
    }


def home(request):
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Спасибо! Заявка отправлена. Администратор свяжется с вами для подтверждения времени.',
            )
            return redirect('home')
        messages.error(request, 'Проверьте форму: некоторые поля заполнены неправильно.')
    else:
        form = AppointmentForm()

    context = get_common_context()
    context.update({
        'page_title': 'Уайтдент — стоматологическая клиника в Новокузнецке',
        'form': form,
    })
    return render(request, 'gallery/index.html', context)


def about(request):
    context = get_common_context()
    context.update({
        'page_title': 'О клинике — Уайтдент',
    })
    return render(request, 'gallery/about.html', context)


def legal_info(request):
    context = get_common_context()
    context.update({
        'page_title': 'Сведения о медицинской организации — Уайтдент',
    })
    return render(request, 'gallery/legal_info.html', context)


def privacy(request):
    context = get_common_context()
    context.update({
        'page_title': 'Политика обработки персональных данных — Уайтдент',
    })
    return render(request, 'gallery/privacy.html', context)


def upload(request):
    """Старый адрес из проекта 3D-галереи оставлен для совместимости."""
    return redirect('home')
