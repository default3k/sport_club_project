from django.core.validators import MinValueValidator, MaxValueValidator;
from django.db import models

class Trener(models.Model):
    """
    Таблица тренеров
    """
    fio = models.CharField(
        'ФИО тренера',
        max_length=100,
    )
    
    telefon = models.CharField(
        'Номер телефона',
        max_length=20,
    )
    
    pasport = models.CharField(
        'Серия и номер паспорта',
        max_length=20,
    )
    
    kategoria = models.CharField(
        'Категория тренера',
        max_length=20,
    )
    
    oklad = models.IntegerField(
        'Оклад',
    )
    
    reiting = models.IntegerField(
        'Рейтинг тренера',
        default=0,
    )
    
    def __str__(self):
        return self.fio
    
    class Meta:
        verbose_name = 'Тренер'
        verbose_name_plural = 'Тренеры'

class Sorevnovanie(models.Model):
    """
    Таблица соревнований
    """
    nazvanie = models.CharField(
        'Название соревнования',
        max_length=100,
    )
    
    vid = models.CharField(
        'Вид соревнования',
        max_length=50,
    )
    
    kategoria = models.CharField(
        'Категория соревнования',
        max_length=50,
    )
    
    mesto = models.CharField(
        'Место проведения',
        max_length=100,
    )
    
    data = models.DateField(
        'Дата проведения',
    )
    
    def __str__(self):
        return f"{self.nazvanie} ({self.data})"
    
    class Meta:
        verbose_name = 'Соревнование'
        verbose_name_plural = 'Соревнования'
        ordering = ['-data']  # Сортировка по дате (новые первые)

class Sportsmen(models.Model):
    """
    Таблица спортсменов
    """
    familiya = models.CharField(
        'Фамилия',
        max_length=50,
    )
    
    imya = models.CharField(
        'Имя',
        max_length=50,
    )
    
    otchestvo = models.CharField(
        'Отчество',
        max_length=50,
        blank=True,  # Может быть пустым
        null=True,   # Может быть NULL
    )
    
    data_rojdeniya = models.DateField(
        'Дата рождения',
    )
    
    kategoria = models.CharField(
        'Категория спортсмена',
        max_length=20,
    )
    
    reiting = models.IntegerField(
        'Рейтинг спортсмена',
        default=0,
    )
    
    # СВЯЗЬ с тренером (у спортсмена ЕСТЬ тренер)
    trener = models.ForeignKey(
        Trener,
        on_delete=models.SET_NULL,  # При удалении тренера ставим NULL
        verbose_name='Тренер',
        null=True,  # Может быть без тренера
        blank=True,  # Можно оставить пустым в форме
        related_name='sportsmeny',  # Как обращаться из тренера
    )
    
    def polnoe_imya(self):
        """Полное ФИО спортсмена"""
        return f"{self.familiya} {self.imya} {self.otchestvo}"
    
    def __str__(self):
        return f"{self.familiya} {self.imya}"
    
    class Meta:
        verbose_name = 'Спортсмен'
        verbose_name_plural = 'Спортсмены'
        ordering = ['familiya', 'imya']

class Rezultat(models.Model):  # Лучше назвать так, чем Info
    """
    Таблица результатов (связь спортсменов и соревнований)
    """
    sportsmen = models.ForeignKey(
        Sportsmen,
        on_delete=models.CASCADE,  # Если удалить спортсмена, удалятся его результаты
        verbose_name='Спортсмен',
        related_name='rezultaty',
    )
    
    sorevnovanie = models.ForeignKey(
        Sorevnovanie,
        on_delete=models.CASCADE,  # Если удалить соревнование, удалятся результаты
        verbose_name='Соревнование',
        related_name='rezultaty',
    )
    
    mesto = models.IntegerField(
        'Занятое место',
        validators=[MinValueValidator(1)],  # Место не может быть меньше 1
    )
    
    # Баллы лучше хранить как числа, а не текст!
    ball_sportsmena = models.IntegerField(
        'Баллы спортсмена',
        default=0,
    )
    
    ball_trenera = models.IntegerField(
        'Баллы тренера',
        default=0,
    )
    
    # Можно автоматически считать баллы:
    @property
    def avtomaticheskie_bally(self):
        """Автоматический расчет баллов за место"""
        ball_za_mesto = {
            1: 100,
            2: 80,
            3: 60,
            4: 40,
            5: 20,
        }
        return ball_za_mesto.get(self.mesto, 0)
    
    def __str__(self):
        return f"{self.sportsmen} - {self.sorevnovanie} ({self.mesto} место)"
    
    class Meta:
        verbose_name = 'Результат'
        verbose_name_plural = 'Результаты'
        unique_together = ['sportsmen', 'sorevnovanie']  # Спортсмен не может участвовать дважды

class Travma(models.Model):  # Лучше отдельная таблица для травм
    """
    Таблица травм спортсменов
    """
    sportsmen = models.ForeignKey(
        Sportsmen,
        on_delete=models.CASCADE,
        verbose_name='Спортсмен',
        related_name='travmy',
    )
    
    vid = models.CharField(
        'Вид травмы',
        max_length=100,
    )
    
    data_polucheniya = models.DateField(
        'Дата получения травмы',
    )
    
    data_vosstanovleniya = models.DateField(
        'Дата восстановления',
        null=True,  # Может быть NULL (еще не восстановился)
        blank=True,
    )
    
    @property
    def aktivna(self):
        """Активна ли травма (не восстановился)"""
        return self.data_vosstanovleniya is None
    
    def __str__(self):
        return f"{self.sportsmen} - {self.vid} ({self.data_polucheniya})"
    
    class Meta:
        verbose_name = 'Травма'
        verbose_name_plural = 'Травмы'