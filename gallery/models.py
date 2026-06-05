from datetime import date

from django.db import models
from django.utils.text import slugify


class SiteInfo(models.Model):
    short_name = models.CharField(max_length=120, default='Уайтдент', verbose_name='Краткое название')
    full_name = models.CharField(
        max_length=255,
        default='ОБЩЕСТВО С ОГРАНИЧЕННОЙ ОТВЕТСТВЕННОСТЬЮ "УАЙТДЕНТ"',
        verbose_name='Полное наименование',
    )
    legal_address = models.CharField(
        max_length=255,
        default='654079, Кемеровская область — Кузбасс, г. Новокузнецк, пр-кт Курако (Куйбышевский р-н), д. 3, кв. 44',
        verbose_name='Юридический адрес',
    )
    actual_address = models.CharField(
        max_length=255,
        default='654000, Кемеровская область, г. Новокузнецк, пр. Курако, д. 3, оф. 44',
        verbose_name='Адрес приёма пациентов',
    )
    phone = models.CharField(max_length=40, default='+7 (3843) 72-54-55', verbose_name='Телефон')
    email = models.EmailField(blank=True, default='info@whitedent.example', verbose_name='Email')
    working_hours = models.CharField(max_length=180, default='Пн–Пт: 09:30–18:00; Сб: 10:00–15:00; Вс: выходной', verbose_name='Режим работы')
    director = models.CharField(max_length=180, default='Востриков Олег Жоржович', verbose_name='Руководитель')
    inn = models.CharField(max_length=20, default='4220031731', verbose_name='ИНН')
    kpp = models.CharField(max_length=20, default='422001001', verbose_name='КПП')
    ogrn = models.CharField(max_length=20, default='1064220013483', verbose_name='ОГРН')
    registered_at = models.DateField(blank=True, null=True, verbose_name='Дата регистрации')
    authorized_capital = models.CharField(max_length=80, default='10 000 ₽', verbose_name='Уставный капитал')
    business_category = models.CharField(max_length=120, default='микробизнес', verbose_name='Категория бизнеса')
    status_text = models.CharField(max_length=180, default='действующая компания', verbose_name='Статус')
    activity_text = models.CharField(max_length=180, default='Стоматологическая практика', verbose_name='Основной вид деятельности')
    license_info = models.TextField(
        blank=True,
        default='Лицензия на осуществление медицинской деятельности № Л041-01161-42/00288442 от 05.07.2013. Лицензирующий орган: Федеральная служба по надзору в сфере здравоохранения. Статус лицензии: действует. Адрес места осуществления деятельности: 654000, Кемеровская область, г. Новокузнецк, пр. Курако, д. 3, оф. 44. Работы/услуги: сестринское дело; стоматология ортопедическая; стоматология терапевтическая.',
        verbose_name='Сведения о лицензии',
    )
    license_file = models.FileField(
        upload_to='licenses/',
        blank=True,
        null=True,
        verbose_name='Файл лицензии / выписки PDF',
        help_text='Загрузите PDF или скан лицензии. Ссылка появится на странице сведений.',
    )
    appointment_rules = models.TextField(
        blank=True,
        default='Запись на приём осуществляется по телефону, через форму на сайте или при личном обращении в клинику. Заявка с сайта не является подтверждённой записью: дату и время приёма подтверждает администратор по телефону.',
        verbose_name='Порядок записи на приём',
    )
    paid_services_rules = models.TextField(
        blank=True,
        default='Платные медицинские услуги оказываются добровольно, на основании договора на оказание платных медицинских услуг, после предоставления пациенту информации об исполнителе, медицинском работнике, объёме, сроках, условиях и стоимости услуг. Итоговая стоимость лечения определяется после осмотра и составления плана лечения.',
        verbose_name='Правила оказания платных медицинских услуг',
    )
    waiting_times = models.CharField(max_length=255, blank=True, default='Срок ожидания планового приёма зависит от выбранной услуги, графика врача и согласуется при записи.', verbose_name='Сроки ожидания')
    accessibility_text = models.TextField(
        blank=True,
        default='Информацию об условиях доступности помещения для инвалидов и маломобильных пациентов, возможности сопровождения и помощи при посещении клиники можно уточнить по телефону администратора.',
        verbose_name='Доступность для инвалидов и маломобильных пациентов',
    )
    supervising_authorities = models.TextField(
        blank=True,
        default='Территориальный орган Росздравнадзора по Кемеровской области — Кузбассу: укажите актуальный телефон и адрес. Управление Роспотребнадзора по Кемеровской области — Кузбассу: укажите актуальный телефон и адрес. Министерство здравоохранения Кузбасса: укажите актуальный телефон и адрес. Перед публикацией замените эти строки на официальные контакты контролирующих органов.',
        verbose_name='Контролирующие органы',
    )
    yandex_map_iframe = models.TextField(
        blank=True,
        default='<iframe src="https://yandex.ru/map-widget/v1/?z=12&ol=biz&oid=1073849947" width="560" height="400" frameborder="0"></iframe>',
        verbose_name='Код карты Яндекс',
    )
    yandex_reviews_url = models.URLField(blank=True, default='https://yandex.ru/maps/org/1073849947/', verbose_name='Ссылка на отзывы Яндекс')
    privacy_policy = models.TextField(
        blank=True,
        default='Политика обработки персональных данных\n\n1. Общие положения\nНастоящая политика определяет порядок обработки и защиты персональных данных пользователей сайта и пациентов ООО «УАЙТДЕНТ». Оператор персональных данных: ОБЩЕСТВО С ОГРАНИЧЕННОЙ ОТВЕТСТВЕННОСТЬЮ «УАЙТДЕНТ», ИНН 4220031731, ОГРН 1064220013483, адрес: 654079, Кемеровская область — Кузбасс, г. Новокузнецк, пр-кт Курако, д. 3, кв. 44.\n\n2. Правовые основания обработки\nОбработка персональных данных осуществляется в соответствии с Федеральным законом от 27.07.2006 № 152-ФЗ «О персональных данных», Федеральным законом от 21.11.2011 № 323-ФЗ «Об основах охраны здоровья граждан в Российской Федерации», Законом РФ «О защите прав потребителей», а также иными применимыми нормативными актами Российской Федерации.\n\n3. Персональные данные, которые могут обрабатываться\nЧерез форму записи на сайте могут обрабатываться: фамилия, имя, отчество или имя пользователя, номер телефона, адрес электронной почты, выбранная услуга, желаемая дата приёма, комментарий пользователя, дата и время отправки формы. Не указывайте в форме сведения о диагнозах, подробные медицинские данные и иную чувствительную информацию, если это не требуется для обратной связи.\n\n4. Цели обработки\nПерсональные данные обрабатываются для связи с пользователем по заявке, предварительной записи на приём, уточнения выбранной услуги, подготовки договора и исполнения обязанностей медицинской организации, а также для выполнения требований законодательства Российской Федерации.\n\n5. Действия с персональными данными\nОператор может осуществлять сбор, запись, систематизацию, накопление, хранение, уточнение, использование, передачу в случаях, предусмотренных законом, обезличивание, блокирование, удаление и уничтожение персональных данных. Обработка может выполняться как с использованием средств автоматизации, так и без них.\n\n6. Срок обработки и хранения\nПерсональные данные обрабатываются не дольше, чем этого требуют цели обработки, договорные отношения и обязательные сроки хранения, установленные законодательством Российской Федерации. Заявки с сайта могут храниться до достижения цели обработки или до отзыва согласия, если отсутствуют иные законные основания для хранения.\n\n7. Передача персональных данных\nОператор не передаёт персональные данные третьим лицам без согласия субъекта, за исключением случаев, предусмотренных законодательством Российской Федерации, включая передачу уполномоченным государственным органам при наличии законных оснований.\n\n8. Меры защиты\nОператор принимает необходимые правовые, организационные и технические меры для защиты персональных данных от неправомерного или случайного доступа, уничтожения, изменения, блокирования, копирования, предоставления и распространения.\n\n9. Права субъекта персональных данных\nПользователь имеет право получать сведения об обработке своих персональных данных, требовать уточнения, блокирования или уничтожения данных, отозвать согласие на обработку, а также обжаловать действия или бездействие оператора в Роскомнадзор или суд.\n\n10. Отзыв согласия и обращения\nДля отзыва согласия или направления обращения свяжитесь с оператором по телефону +7 (3843) 72-54-55 или по email, указанному на сайте. Если email является временной заглушкой, замените его в админ-панели до публикации сайта.\n\n11. Изменение политики\nОператор вправе обновлять настоящую политику. Актуальная редакция размещается на странице сайта «Политика обработки персональных данных».',
        verbose_name='Политика обработки персональных данных',
    )
    personal_data_consent = models.TextField(
        blank=True,
        default='Нажимая кнопку отправки формы, я подтверждаю, что ознакомлен(а) с Политикой обработки персональных данных и даю ООО «УАЙТДЕНТ» согласие на обработку моих персональных данных: имени, телефона, email, выбранной услуги, желаемой даты приёма и комментария. Цель обработки — обратная связь, предварительная запись на приём и уточнение информации по моей заявке. Согласие действует до достижения цели обработки или до его отзыва, если иное не установлено законодательством Российской Федерации.',
        verbose_name='Согласие на обработку персональных данных',
    )
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Обновлено')

    class Meta:
        verbose_name = 'Данные клиники'
        verbose_name_plural = 'Данные клиники'

    def __str__(self):
        return self.short_name

    @classmethod
    def current(cls):
        obj = cls.objects.first()
        if obj:
            return obj
        return cls.objects.create(registered_at=date(2006, 9, 13))


class Service(models.Model):
    title = models.CharField(max_length=160, verbose_name='Название услуги')
    slug = models.SlugField(max_length=180, blank=True, unique=True, verbose_name='URL-метка')
    short_description = models.TextField(verbose_name='Краткое описание')
    price = models.CharField(max_length=120, default='уточняется на консультации', verbose_name='Цена')
    duration = models.CharField(max_length=80, blank=True, default='', verbose_name='Длительность')
    category = models.CharField(max_length=120, blank=True, default='', verbose_name='Категория')
    icon = models.CharField(max_length=10, blank=True, default='🦷', verbose_name='Иконка')
    order = models.PositiveIntegerField(default=100, verbose_name='Порядок')
    is_active = models.BooleanField(default=True, verbose_name='Показывать на сайте')

    class Meta:
        ordering = ['order', 'title']
        verbose_name = 'Услуга'
        verbose_name_plural = 'Услуги'

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title, allow_unicode=True) or 'service'
            slug = base_slug
            counter = 1
            while Service.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                counter += 1
                slug = f'{base_slug}-{counter}'
            self.slug = slug
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title


class Doctor(models.Model):
    name = models.CharField(max_length=180, verbose_name='ФИО врача')
    position = models.CharField(max_length=180, default='Врач-стоматолог', verbose_name='Должность')
    photo = models.ImageField(upload_to='doctors/', blank=True, null=True, verbose_name='Фото')
    experience = models.CharField(max_length=120, blank=True, default='Приём по предварительной записи', verbose_name='Опыт / приём')
    education = models.TextField(blank=True, default='', verbose_name='Образование')
    certificate = models.TextField(blank=True, default='', verbose_name='Сертификат / аккредитация')
    schedule = models.CharField(max_length=180, blank=True, default='по предварительной записи', verbose_name='График приёма')
    description = models.TextField(blank=True, default='', verbose_name='Описание')
    order = models.PositiveIntegerField(default=100, verbose_name='Порядок')
    is_active = models.BooleanField(default=True, verbose_name='Показывать на сайте')

    class Meta:
        ordering = ['order', 'name']
        verbose_name = 'Врач'
        verbose_name_plural = 'Врачи'

    def __str__(self):
        return self.name


class Appointment(models.Model):
    full_name = models.CharField(max_length=120, verbose_name='Имя пациента')
    phone = models.CharField(max_length=30, verbose_name='Телефон')
    email = models.EmailField(blank=True, verbose_name='Email')
    service = models.CharField(max_length=160, blank=True, default='Первичная консультация', verbose_name='Услуга')
    preferred_date = models.DateField(blank=True, null=True, verbose_name='Желаемая дата')
    comment = models.TextField(blank=True, verbose_name='Комментарий')
    consent = models.BooleanField(default=False, verbose_name='Согласие на обработку персональных данных')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата заявки')
    is_processed = models.BooleanField(default=False, verbose_name='Обработана')

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Заявка на приём'
        verbose_name_plural = 'Заявки на приём'

    def __str__(self):
        return f'{self.full_name} — {self.service}'
