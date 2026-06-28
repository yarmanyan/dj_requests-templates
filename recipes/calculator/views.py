from django.shortcuts import render
from django.http import Http404

DATA = {
    'omlet': {
        'яйца, шт': 2,
        'молоко, л': 0.1,
        'соль, ч.л.': 0.5,
    },
    'pasta': {
        'макароны, г': 0.3,
        'сыр, г': 0.05,
    },
    'buter': {
        'хлеб, ломтик': 1,
        'колбаса, ломтик': 1,
        'сыр, ломтик': 1,
        'помидор, ломтик': 1,
    },
    # можете добавить свои рецепты ;)
}


def dish_view(request, dish_name):
    """
    Обработчик для отображения рецепта блюда.

    Args:
        request: объект HTTP-запроса
        dish_name: название блюда (из URL)

    Returns:
        HttpResponse: страница с ингредиентами
    """
    # Проверяем, есть ли такой рецепт
    if dish_name not in DATA:
        raise Http404(f"Рецепт '{dish_name}' не найден")

    # Получаем рецепт
    recipe = DATA[dish_name].copy()

    # Получаем параметр servings из GET-запроса
    servings = request.GET.get('servings')

    # Если параметр передан, умножаем все ингредиенты
    if servings:
        try:
            servings = int(servings)
            if servings <= 0:
                raise ValueError("Количество порций должно быть положительным")

            # Умножаем каждый ингредиент на количество порций
            for ingredient, amount in recipe.items():
                recipe[ingredient] = amount * servings

        except (ValueError, TypeError):
            # Если передано не число или отрицательное значение — игнорируем
            pass

    context = {
        'recipe': recipe,
        'dish_name': dish_name,
        'servings': servings if servings else 1,
    }

    return render(request, 'calculator/index.html', context)


def home_view(request):
    """
    Обработчик главной страницы.
    Отображает список всех доступных рецептов.

    Args:
        request: объект HTTP-запроса

    Returns:
        HttpResponse: страница со списком рецептов
    """
    # Получаем список всех доступных блюд
    dishes = list(DATA.keys())

    context = {
        'dishes': dishes,
    }

    return render(request, 'calculator/home.html', context)