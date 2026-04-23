import pytest
from requests import HTTPError

from src.task2 import YandexDiskClient, Config_


@pytest.fixture
def create_yandex_disk():
    token = Config_.yandex_dict_token()
    yandex_disk = YandexDiskClient(token)
    yield yandex_disk
    del yandex_disk


@pytest.fixture
def create_yandex_disk_delete_folder(create_yandex_disk):
    yield create_yandex_disk
    create_yandex_disk.delete_folder('MyTest')


@pytest.mark.parametrize('token, expected',
                         (
                                 ('y0__xDVjdnwjblgMgmJDtqxYud61Kf77WjNXs3nFKzbOKz4uw', False),
                                 (Config_.yandex_dict_token(), True)
                         ))
def test_yandex_disk_token_verification(token, expected):
    print(f'{token}')
    result = YandexDiskClient.request_disk_data(token)
    assert result == expected, f'Не удалось подключиться к YandexDisk по {token=}'


def test_yandex_disk_create_folder(create_yandex_disk_delete_folder):
    folder = 'MyTest'
    expected = 201
    result = create_yandex_disk_delete_folder.create_folder(folder)
    assert result == expected, f'При создании папки {folder} произошла ошибка статуса: ожидаемая {expected}, полученное значение {result}'

    expected = 409
    result = create_yandex_disk_delete_folder.create_folder(folder)
    assert result == expected, f'При создании папки {folder} произошла ошибка статуса: ожидаемая {expected}, полученное значение {result}'


def test_yandex_disk_folder_exists(create_yandex_disk_delete_folder):
    folder = 'MyTest'
    expected = 201
    result = create_yandex_disk_delete_folder.create_folder(folder)
    assert result == expected, f'При создании папки {folder} произошла ошибка статуса: ожидаемая {expected}, полученное значение {result}'

    expected = []
    result = create_yandex_disk_delete_folder.get_info_files(folder)
    result = result['_embedded']['items'] if result else None
    assert result == expected, f'При создании папки {folder} произошла ошибка статуса: ожидаемая {expected}, полученное значение {result}'


def test_yandex_disk_folder_not_exists(create_yandex_disk):
    folder = 'MyTest'
    with pytest.raises(HTTPError):
        create_yandex_disk.get_info_files(folder)
