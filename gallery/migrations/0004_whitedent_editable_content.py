from django.db import migrations, models
import django.db.models.deletion


def seed_whitedent_data(apps, schema_editor):
    SiteInfo = apps.get_model('gallery', 'SiteInfo')
    Service = apps.get_model('gallery', 'Service')
    Doctor = apps.get_model('gallery', 'Doctor')

    if not SiteInfo.objects.exists():
        SiteInfo.objects.create(
            short_name='Уайтдент',
            full_name='ОБЩЕСТВО С ОГРАНИЧЕННОЙ ОТВЕТСТВЕННОСТЬЮ "УАЙТДЕНТ"',
            legal_address='654079, Кемеровская Область - Кузбасс, г. Новокузнецк, пр-кт Курако (Куйбышевский Р-Н), д. 3, кв. 44',
            actual_address='Кемеровская область — Кузбасс, Новокузнецк, проспект Курако, 3',
            phone='+7 (3843) 72-54-55',
            working_hours='Пн–Пт: 09:00–19:00, Сб: по записи',
            director='Востриков Олег Жоржович',
            inn='4220031731',
            kpp='422001001',
            ogrn='1064220013483',
            registered_at='2006-09-13',
            authorized_capital='10 000 ₽',
            business_category='микробизнес',
            status_text='действующая компания',
            activity_text='Стоматологическая практика',
            license_info='Укажите номер, дату выдачи, срок действия и орган, выдавший лицензию на медицинскую деятельность.',
            appointment_rules='Запись осуществляется по телефону, через форму на сайте или при личном обращении. Точное время приёма подтверждает администратор.',
            paid_services_rules='Платные медицинские услуги оказываются на основании договора после информирования пациента об объёме, условиях и стоимости услуг.',
            waiting_times='Срок ожидания зависит от услуги и согласуется при записи.',
            accessibility_text='При необходимости уточните условия доступности помещения для маломобильных пациентов по телефону клиники.',
            supervising_authorities='Укажите контакты территориального органа Росздравнадзора, Роспотребнадзора и органа управления здравоохранением субъекта РФ.',
            yandex_map_iframe='<iframe src="https://yandex.ru/map-widget/v1/?z=12&ol=biz&oid=1073849947" width="560" height="400" frameborder="0"></iframe>',
            yandex_reviews_url='https://yandex.ru/maps/org/1073849947/',
            privacy_policy='Здесь размещается политика обработки персональных данных оператора. Перед публикацией согласуйте текст с ответственным за персональные данные.',
            personal_data_consent='Нажимая кнопку отправки формы, пациент подтверждает согласие на обработку персональных данных для связи по заявке.',
        )

    services = [
        ('Первичная консультация стоматолога', 'Осмотр, сбор жалоб, рекомендации и предварительный план лечения.', 'стоимость уточняется по телефону', '🦷', 10),
        ('Лечение зубов', 'Лечение кариеса, восстановление формы зуба и устранение боли.', 'по плану лечения', '🛠️', 20),
        ('Профессиональная гигиена', 'Удаление зубных отложений, полировка и рекомендации по домашнему уходу.', 'по записи', '✨', 30),
        ('Эстетическая реставрация', 'Восстановление формы и внешнего вида зубов с индивидуальным подбором материала.', 'по плану лечения', '😁', 40),
        ('Протезирование', 'Восстановление отсутствующих или сильно повреждённых зубов.', 'по плану лечения', '🔩', 50),
        ('Срочный приём при боли', 'Помощь при острой боли, сколах, воспалении и других неотложных ситуациях.', 'по телефону', '🚑', 60),
    ]
    for title, description, price, icon, order in services:
        Service.objects.get_or_create(
            title=title,
            defaults={
                'slug': title.lower().replace(' ', '-'),
                'short_description': description,
                'price': price,
                'icon': icon,
                'order': order,
                'is_active': True,
            },
        )

    Doctor.objects.get_or_create(
        name='Востриков Олег Жоржович',
        defaults={
            'position': 'Врач-стоматолог',
            'experience': 'Приём по предварительной записи',
            'schedule': 'по предварительной записи',
            'description': 'Проводит консультации, диагностику и лечение пациентов клиники «Уайтдент».',
            'order': 10,
            'is_active': True,
        },
    )


class Migration(migrations.Migration):

    dependencies = [
        ('gallery', '0003_dental_redesign'),
    ]

    operations = [
        migrations.CreateModel(
            name='Doctor',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('name', models.CharField(max_length=180, verbose_name='ФИО врача')),
                ('position', models.CharField(default='Врач-стоматолог', max_length=180, verbose_name='Должность')),
                ('photo', models.ImageField(blank=True, null=True, upload_to='doctors/', verbose_name='Фото')),
                ('experience', models.CharField(blank=True, default='Приём по предварительной записи', max_length=120, verbose_name='Опыт / приём')),
                ('education', models.TextField(blank=True, default='', verbose_name='Образование')),
                ('certificate', models.TextField(blank=True, default='', verbose_name='Сертификат / аккредитация')),
                ('schedule', models.CharField(blank=True, default='по предварительной записи', max_length=180, verbose_name='График приёма')),
                ('description', models.TextField(blank=True, default='', verbose_name='Описание')),
                ('order', models.PositiveIntegerField(default=100, verbose_name='Порядок')),
                ('is_active', models.BooleanField(default=True, verbose_name='Показывать на сайте')),
            ],
            options={
                'verbose_name': 'Врач',
                'verbose_name_plural': 'Врачи',
                'ordering': ['order', 'name'],
            },
        ),
        migrations.CreateModel(
            name='Service',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('title', models.CharField(max_length=160, verbose_name='Название услуги')),
                ('slug', models.SlugField(blank=True, max_length=180, unique=True, verbose_name='URL-метка')),
                ('short_description', models.TextField(verbose_name='Краткое описание')),
                ('price', models.CharField(default='уточняется на консультации', max_length=120, verbose_name='Цена')),
                ('duration', models.CharField(blank=True, default='', max_length=80, verbose_name='Длительность')),
                ('category', models.CharField(blank=True, default='', max_length=120, verbose_name='Категория')),
                ('icon', models.CharField(blank=True, default='🦷', max_length=10, verbose_name='Иконка')),
                ('order', models.PositiveIntegerField(default=100, verbose_name='Порядок')),
                ('is_active', models.BooleanField(default=True, verbose_name='Показывать на сайте')),
            ],
            options={
                'verbose_name': 'Услуга',
                'verbose_name_plural': 'Услуги',
                'ordering': ['order', 'title'],
            },
        ),
        migrations.CreateModel(
            name='SiteInfo',
            fields=[
                ('id', models.BigAutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
                ('short_name', models.CharField(default='Уайтдент', max_length=120, verbose_name='Краткое название')),
                ('full_name', models.CharField(default='ОБЩЕСТВО С ОГРАНИЧЕННОЙ ОТВЕТСТВЕННОСТЬЮ "УАЙТДЕНТ"', max_length=255, verbose_name='Полное наименование')),
                ('legal_address', models.CharField(default='654079, Кемеровская Область - Кузбасс, г. Новокузнецк, пр-кт Курако (Куйбышевский Р-Н), д. 3, кв. 44', max_length=255, verbose_name='Юридический адрес')),
                ('actual_address', models.CharField(default='Кемеровская область — Кузбасс, Новокузнецк, проспект Курако, 3', max_length=255, verbose_name='Адрес приёма пациентов')),
                ('phone', models.CharField(default='+7 (3843) 72-54-55', max_length=40, verbose_name='Телефон')),
                ('email', models.EmailField(blank=True, default='', max_length=254, verbose_name='Email')),
                ('working_hours', models.CharField(default='Пн–Пт: 09:00–19:00, Сб: по записи', max_length=180, verbose_name='Режим работы')),
                ('director', models.CharField(default='Востриков Олег Жоржович', max_length=180, verbose_name='Руководитель')),
                ('inn', models.CharField(default='4220031731', max_length=20, verbose_name='ИНН')),
                ('kpp', models.CharField(default='422001001', max_length=20, verbose_name='КПП')),
                ('ogrn', models.CharField(default='1064220013483', max_length=20, verbose_name='ОГРН')),
                ('registered_at', models.DateField(blank=True, null=True, verbose_name='Дата регистрации')),
                ('authorized_capital', models.CharField(default='10 000 ₽', max_length=80, verbose_name='Уставный капитал')),
                ('business_category', models.CharField(default='микробизнес', max_length=120, verbose_name='Категория бизнеса')),
                ('status_text', models.CharField(default='действующая компания', max_length=180, verbose_name='Статус')),
                ('activity_text', models.CharField(default='Стоматологическая практика', max_length=180, verbose_name='Основной вид деятельности')),
                ('license_info', models.TextField(blank=True, default='Укажите номер, дату выдачи, срок действия и орган, выдавший лицензию на медицинскую деятельность.', verbose_name='Сведения о лицензии')),
                ('appointment_rules', models.TextField(blank=True, default='Запись осуществляется по телефону, через форму на сайте или при личном обращении. Точное время приёма подтверждает администратор.', verbose_name='Порядок записи на приём')),
                ('paid_services_rules', models.TextField(blank=True, default='Платные медицинские услуги оказываются на основании договора после информирования пациента об объёме, условиях и стоимости услуг.', verbose_name='Правила оказания платных медицинских услуг')),
                ('waiting_times', models.CharField(blank=True, default='Срок ожидания зависит от услуги и согласуется при записи.', max_length=255, verbose_name='Сроки ожидания')),
                ('accessibility_text', models.TextField(blank=True, default='При необходимости уточните условия доступности помещения для маломобильных пациентов по телефону клиники.', verbose_name='Доступность для инвалидов и маломобильных пациентов')),
                ('supervising_authorities', models.TextField(blank=True, default='Укажите контакты территориального органа Росздравнадзора, Роспотребнадзора и органа управления здравоохранением субъекта РФ.', verbose_name='Контролирующие органы')),
                ('yandex_map_iframe', models.TextField(blank=True, default='<iframe src="https://yandex.ru/map-widget/v1/?z=12&ol=biz&oid=1073849947" width="560" height="400" frameborder="0"></iframe>', verbose_name='Код карты Яндекс')),
                ('yandex_reviews_url', models.URLField(blank=True, default='https://yandex.ru/maps/org/1073849947/', verbose_name='Ссылка на отзывы Яндекс')),
                ('privacy_policy', models.TextField(blank=True, default='Здесь размещается политика обработки персональных данных оператора. Перед публикацией согласуйте текст с ответственным за персональные данные.', verbose_name='Политика обработки персональных данных')),
                ('personal_data_consent', models.TextField(blank=True, default='Нажимая кнопку отправки формы, пациент подтверждает согласие на обработку персональных данных для связи по заявке.', verbose_name='Согласие на обработку персональных данных')),
                ('updated_at', models.DateTimeField(auto_now=True, verbose_name='Обновлено')),
            ],
            options={
                'verbose_name': 'Данные клиники',
                'verbose_name_plural': 'Данные клиники',
            },
        ),
        migrations.AlterField(
            model_name='appointment',
            name='service',
            field=models.CharField(blank=True, default='Первичная консультация', max_length=160, verbose_name='Услуга'),
        ),
        migrations.AddField(
            model_name='appointment',
            name='consent',
            field=models.BooleanField(default=False, verbose_name='Согласие на обработку персональных данных'),
        ),
        migrations.RunPython(seed_whitedent_data, migrations.RunPython.noop),
    ]
