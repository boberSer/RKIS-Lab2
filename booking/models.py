from django.db import models
from django.core.validators import MinValueValidator


class Service(models.Model):
    name = models.CharField('Название', max_length=100)
    price = models.DecimalField('Цена, ₽', max_digits=8, decimal_places=2,
                                validators=[MinValueValidator(0)])
    duration = models.PositiveIntegerField('Длительность, мин', validators=[MinValueValidator(1)])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'услуга'
        verbose_name_plural = 'услуги'


class Box(models.Model):
    name = models.CharField('Бокс', max_length=40, unique=True)
    kind = models.CharField('Тип', max_length=5, choices=[('car', 'Легковой'), ('truck', 'Грузовой')])

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'бокс'
        verbose_name_plural = 'боксы'


class Order(models.Model):
    start = models.DateTimeField('Дата и время')
    box = models.ForeignKey(Box, on_delete=models.CASCADE, verbose_name='Бокс')
    service = models.ForeignKey(Service, on_delete=models.CASCADE, verbose_name='Услуга')
    client = models.CharField('Клиент', max_length=80)
    phone = models.CharField('Телефон', max_length=24)

    def __str__(self):
        return f'{self.client} — {self.service}'

    class Meta:
        verbose_name = 'заявка'
        verbose_name_plural = 'заявки'
