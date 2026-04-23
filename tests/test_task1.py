import pytest

from src.task1 import longest_film, solve, vote


@pytest.mark.parametrize('film_1, film_2, film_3, expected',
                         (
                                 ('Аладин', 'Мадагаскар', 'Бетховен', 'Мадагаскар'),
                                 ('Железный Человек', 'Стражи Галактики 2', 'Капитан Америка', 'Стражи Галактики 2'),
                                 ('Бумер', 'Бумер: Фильм второй', 'Бумеранг', 'Бумер: Фильм второй'),
                                 ('Гарри Поттер и философский камень', 'Пираты Карибского моря: На странных берегах',
                                  'ВАЛЛ·И', 'Пираты Карибского моря: На странных берегах'),
                                 ('Ирония судьбы, или С легким паром!', 'Иван Васильевич меняет профессию ',
                                  'Джентльмены удачи а', 'Ирония судьбы, или С легким паром!')
                         ))
def test_longest_film(film_1, film_2, film_3, expected):
    result = longest_film(film_1, film_2, film_3)
    assert result == expected, f'Ожидаемое название фильма {expected}, а получено {result}'


def test_longest_film_error_invalid_number_films_1():
    with pytest.raises(TypeError):
        longest_film(film_1='Аладин', film_2='Мадагаскар')


def test_longest_film_error_invalid_number_films_2():
    with pytest.raises(TypeError):
        longest_film(film_3='Аладин')


def test_solve():
    phrases = ["нажал кабан на баклажан", "дом как комод", "рвал дед лавр", "азот калий и лактоза",
               "а собака боса", "тонет енот", "карман мрак", "пуст суп"]
    expected = ["нажал кабан на баклажан", "рвал дед лавр", "азот калий и лактоза",
                "а собака боса", "тонет енот", "пуст суп"]

    result = solve(phrases)
    assert result == expected, f"Неверный результат: {result}"


@pytest.mark.parametrize('v1, v2, v3, v4, v5, v6, expected',
                         (
                                 (1, 1, 1, 2, 5, 1, 1),
                                 (2, 3, 4, 2, 4, 4, 4),
                                 (5, 5, 6, 6, 2, 3, 5)
                         ))
def test_vote(v1, v2, v3, v4, v5, v6, expected):
    result = vote([v1, v2, v3, v4, v5, v6])
    assert result == expected


def test_vote_checking_empty_list():
    list_ = []
    expected = -1
    result = vote(list_)
    assert result == expected
