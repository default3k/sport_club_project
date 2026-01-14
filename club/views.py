# Импортируем нужные модули
from django.shortcuts import render
from django.http import HttpResponse
from .models import Trener, Sportsmen, Sorevnovanie, Rezultat, Travma
from datetime import date  # Для работы с датами

# 1. ГЛАВНАЯ СТРАНИЦА (самая простая)
def glavnaya(request):
    """
    Главная страница - показываем статистику
    """
    # Собираем статистику
    vsego_sportsmenov = Sportsmen.objects.count()  # Сколько всего спортсменов
    vsego_trenerov = Trener.objects.count()        # Сколько всего тренеров
    vsego_sorevnovanij = Sorevnovanie.objects.count()  # Сколько соревнований
    
    # Активные травмы (дата восстановления пустая)
    aktivnyh_travm = Travma.objects.filter(data_vosstanovleniya__isnull=True).count()
    
    # Топ-5 спортсменов по рейтингу
    top_sportsmeny = Sportsmen.objects.order_by('-reiting')[:5]
    
    # Ближайшие соревнования (будущие даты)
    blizhajshie_sorevnovania = Sorevnovanie.objects.filter(
        data__gte=date.today()  # Дата больше или равна сегодняшней
    ).order_by('data')[:5]  # Сортируем по дате, берем первые 5
    
    # Отдаем всё в шаблон
    return render(request, 'home.html', {
        'vsego_sportsmenov': vsego_sportsmenov,
        'vsego_trenerov': vsego_trenerov,
        'vsego_sorevnovanij': vsego_sorevnovanij,
        'aktivnyh_travm': aktivnyh_travm,
        'top_sportsmeny': top_sportsmeny,
        'blizhajshie_sorevnovania': blizhajshie_sorevnovania,
    })

# 2. СПИСОК СПОРТСМЕНОВ
def spisok_sportsmenov(request):
    """
    Показываем всех спортсменов
    """
    # Берем всех спортсменов из базы
    # select_related('trener') - загружаем сразу данные тренера (для скорости)
    sportsmeny = Sportsmen.objects.select_related('trener').all()
    
    # Отдаем в шаблон
    return render(request, 'sportsmeny.html', {
        'sportsmeny': sportsmeny  # Передаем список спортсменов
    })

# 3. СПИСОК ТРЕНЕРОВ  
def spisok_trenerov(request):
    """
    Показываем всех тренеров
    """
    trenery = Trener.objects.all()  # Все тренеры из базы
    
    return render(request, 'trenery.html', {
        'trenery': trenery
    })

# 4. СПИСОК СОРЕВНОВАНИЙ
def spisok_sorevnovanij(request):
    """
    Показываем все соревнования
    """
    sorevnovania = Sorevnovanie.objects.all().order_by('-data')  # Сортировка: новые первые
    
    return render(request, 'sorevnovania.html', {
        'sorevnovania': sorevnovania,
        'today': date.today()  # Передаем сегодняшнюю дату для сравнения
    })

# 5. ДЕТАЛЬНАЯ ИНФОРМАЦИЯ О СПОРТСМЕНЕ (опционально)
def detal_sportsmena(request, id):
    """
    Показываем информацию об одном спортсмене
    """
    try:
        # Ищем спортсмена по ID
        sportsmen = Sportsmen.objects.get(id=id)
        
        # Результаты этого спортсмена
        rezultaty = Rezultat.objects.filter(sportsmen=sportsmen)
        
        # Травмы этого спортсмена
        travmy = Travma.objects.filter(sportsmen=sportsmen)
        
        return render(request, 'detal_sportsmena.html', {
            'sportsmen': sportsmen,
            'rezultaty': rezultaty,
            'travmy': travmy,
        })
    except Sportsmen.DoesNotExist:
        # Если спортсмен не найден
        return HttpResponse("Спортсмен не найден", status=404)

# 6. ПОИСК (опционально)
def poisk(request):
    """
    Поиск спортсменов по фамилии
    """
    zapros = request.GET.get('q', '')  # Получаем запрос из формы
    
    if zapros:
        # Ищем спортсменов, у которых фамилия содержит запрос
        resultaty = Sportsmen.objects.filter(familiya__icontains=zapros)
    else:
        resultaty = []  # Пустой список, если запроса нет
    
    return render(request, 'poisk.html', {
        'zapros': zapros,
        'resultaty': resultaty
    })

# 7. ПРОСТАЯ СТРАНИЦА О САЙТЕ
def about(request):
    """
    Страница "О нас"
    """
    return render(request, 'about.html')

# 8. ТЕСТОВАЯ СТРАНИЦА (чтобы проверить, что всё работает)
def test(request):
    """
    Простая тестовая страница
    """
    return HttpResponse("✅ Django работает! Молодец!")