# Generated for dental redesign
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('gallery', '0002_asset_image'),
    ]

    operations = [
        migrations.CreateModel(
            name='Appointment',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('full_name', models.CharField(max_length=120, verbose_name='Имя пациента')),
                ('phone', models.CharField(max_length=30, verbose_name='Телефон')),
                ('email', models.EmailField(blank=True, max_length=254, verbose_name='Email')),
                ('service', models.CharField(choices=[('consultation', 'Первичная консультация'), ('hygiene', 'Профессиональная гигиена'), ('therapy', 'Лечение зубов'), ('whitening', 'Отбеливание'), ('orthodontics', 'Ортодонтия'), ('implantation', 'Имплантация'), ('emergency', 'Острая боль')], default='consultation', max_length=30, verbose_name='Услуга')),
                ('preferred_date', models.DateField(blank=True, null=True, verbose_name='Желаемая дата')),
                ('comment', models.TextField(blank=True, verbose_name='Комментарий')),
                ('created_at', models.DateTimeField(auto_now_add=True, verbose_name='Дата заявки')),
                ('is_processed', models.BooleanField(default=False, verbose_name='Обработана')),
            ],
            options={
                'verbose_name': 'Заявка на приём',
                'verbose_name_plural': 'Заявки на приём',
                'ordering': ['-created_at'],
            },
        ),
        migrations.DeleteModel(
            name='Asset',
        ),
    ]
