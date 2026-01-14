import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sportclub.settings')
django.setup()

from club.models import Trener, Sportsmen, Sorevnovanie
from datetime import date

# Очищаем старые данные
Sportsmen.objects.all().delete()
Trener.objects.all().delete()
Sorevnovanie.objects.all().delete()

# 1. Создаем тренеров
trener1 = Trener.objects.create(
    fio="Иванов Иван Иванович",
    telefon="+7 (495) 123-45-67",
    pasport="4500 123456",
    kategoria="1",
    oklad=50000,
    reiting=250
)

trener2 = Trener.objects.create(
    fio="Петрова Анна Сергеевна",
    telefon="+7 (812) 987-65-43",
    pasport="4500 654321",
    kategoria="2",
    oklad=40000,
    reiting=180
)

print("✅ Созданы тренеры")

# 2. Создаем спортсменов
sportsmen1 = Sportsmen.objects.create(
    familiya="Сидоров",
    imya="Алексей",
    otchestvo="Петрович",
    data_rojdeniya=date(2000, 5, 15),
    kategoria="1",
    reiting=300,
    trener=trener1
)

sportsmen2 = Sportsmen.objects.create(
    familiya="Козлова",
    imya="Мария",
    otchestvo="Владимировна",
    data_rojdeniya=date(2002, 8, 22),
    kategoria="2",
    reiting=200,
    trener=trener1
)

sportsmen3 = Sportsmen.objects.create(
    familiya="Смирнов",
    imya="Дмитрий",
    otchestvo="Александрович",
    data_rojdeniya=date(2001, 3, 10),
    kategoria="3",
    reiting=150,
    trener=trener2
)

print("✅ Созданы спортсмены")

# 3. Создаем соревнования
sorev1 = Sorevnovanie.objects.create(
    nazvanie="Чемпионат города",
    vid="Городское",
    kategoria="Любительское",
    mesto="Спорткомплекс 'Олимп'",
    data=date(2024, 6, 15)
)

sorev2 = Sorevnovanie.objects.create(
    nazvanie="Кубок области",
    vid="Областное",
    kategoria="Профессиональное",
    mesto="Дворец спорта",
    data=date(2024, 7, 20)
)

print("✅ Созданы соревнования")

print("\n" + "="*50)
print("✅ Тестовые данные созданы!")
print("="*50)
print(f"Тренеров: {Trener.objects.count()}")
print(f"Спортсменов: {Sportsmen.objects.count()}")
print(f"Соревнований: {Sorevnovanie.objects.count()}")
print("\nЗапустите сервер: python manage.py runserver")
print("Откройте: http://127.0.0.1:8000/")