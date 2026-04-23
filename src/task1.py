def longest_film(film_1: str, film_2: str,film_3: str) -> str:
    """
    На вход программе подаётся названия трёх фильмов. Программа должна вернуть самое длинное название фильма.
    :param film_1:
    :param film_2:
    :param film_3:
    :return:
        str or TypeError
    """
    if film_1 is None or film_2 is None or film_3 is None:
        raise TypeError
    # Напишите ваш код здесь
    return max(film_1, film_2, film_3, key=len)


def solve(phrases: list):
    """
    Напишите программу, которая выведет все фразы из списка phrases, которые являются палиндромами:
    phrases = [
           "нажал кабан на баклажан",
           "дом как комод",
           "рвал дед лавр",
           "азот калий и лактоза",
           "а собака боса",
           "тонет енот",
           "карман мрак",
           "пуст суп"
    ]
    :param phrases:
    :return:
    """
    result = [] # список палиндромов
    for phrase in phrases: # пройдите циклом по всем фразам
        str_ = phrase.replace(" ", "") # сохраните фразу без пробелов
        value = list(str_)[::-1]
        print(value)
        if str_ == "".join(value): # сравните фразу с ней же, развернутой наоборот (через [::-1])
            result.append(phrase)
    return result


def vote(votes: list) -> int:
    """
    Вывести число, которое встречается чаще всего. Максимальное число голосов всегда уникально.
    :param votes:
    :return:
    """
    if not votes:
        return -1
    result = {}
    for value in votes:
        result[value] = result.setdefault(value, 0) + 1
    # return list(dict(sorted(result.items(), key=lambda x: x[1], reverse = True)).keys())[0]
    return max(result, key=result.get)

