from django import forms

from .models import Appointment, Service, SiteInfo


class AppointmentForm(forms.ModelForm):
    consent = forms.BooleanField(
        required=True,
        label='Я согласен(на) на обработку персональных данных для связи по заявке',
        widget=forms.CheckboxInput(attrs={'class': 'form-checkbox'}),
    )

    class Meta:
        model = Appointment
        fields = ['full_name', 'phone', 'email', 'service', 'preferred_date', 'comment', 'consent']
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Ваше имя',
                'autocomplete': 'name',
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': '+7 (___) ___-__-__',
                'autocomplete': 'tel',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'form-input',
                'placeholder': 'email@example.com',
                'autocomplete': 'email',
            }),
            'service': forms.Select(attrs={'class': 'form-input'}),
            'preferred_date': forms.DateInput(attrs={
                'class': 'form-input',
                'type': 'date',
            }),
            'comment': forms.Textarea(attrs={
                'class': 'form-input form-textarea',
                'placeholder': 'Кратко опишите вопрос или желаемую услугу',
                'rows': 4,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        services = Service.objects.filter(is_active=True).order_by('order', 'title')
        choices = [('', 'Выберите услугу')]
        choices += [(service.title, service.title) for service in services]
        if len(choices) == 1:
            choices += [
                ('Первичная консультация', 'Первичная консультация'),
                ('Лечение зубов', 'Лечение зубов'),
                ('Профессиональная гигиена', 'Профессиональная гигиена'),
            ]
        self.fields['service'].choices = choices
        self.fields['service'].required = True

    def clean_phone(self):
        phone = self.cleaned_data['phone'].strip()
        digits_count = sum(char.isdigit() for char in phone)
        if digits_count < 10:
            raise forms.ValidationError('Введите корректный номер телефона.')
        return phone

    def clean_consent(self):
        consent = self.cleaned_data.get('consent')
        if not consent:
            raise forms.ValidationError('Для отправки заявки нужно согласие на обработку персональных данных.')
        return consent


class SiteInfoAdminForm(forms.ModelForm):
    class Meta:
        model = SiteInfo
        fields = '__all__'
        widgets = {
            'license_info': forms.Textarea(attrs={'rows': 5}),
            'appointment_rules': forms.Textarea(attrs={'rows': 4}),
            'paid_services_rules': forms.Textarea(attrs={'rows': 4}),
            'accessibility_text': forms.Textarea(attrs={'rows': 4}),
            'supervising_authorities': forms.Textarea(attrs={'rows': 5}),
            'privacy_policy': forms.Textarea(attrs={'rows': 8}),
            'personal_data_consent': forms.Textarea(attrs={'rows': 5}),
            'yandex_map_iframe': forms.Textarea(attrs={'rows': 4}),
        }
