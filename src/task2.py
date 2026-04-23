import requests
import os


class Config_:
    __YANDEX_DICT_TOKEN = os.getenv('YANDEX_DICT_TOKEN', '')

    @classmethod
    def yandex_dict_token(cls):
        return cls.__YANDEX_DICT_TOKEN


class YandexDiskClient:
    BASE_URL = "https://cloud-api.yandex.net"
    TAG = 'YandexDiskClient'

    def __init__(self, token):
        self.__token = token

    @property
    def token(self):
        return self.__token

    def __get_base_headers(self):
        return {
            "Authorization": f'OAuth {self.__token}'
        }

    @classmethod
    def request_disk_data(cls, token) -> bool:
        '''
        возвращает статус подключения к диску пользователя по переданному token
        :param token:
        :return:
        '''
        response = requests.get(f'{cls.BASE_URL}/v1/disk/',
                                headers={"Authorization": f'OAuth {token}'})
        return response.status_code == 200

    def create_folder(self, path) -> int:
        '''
        создание папки на диске
        :param path: Путь к создаваемой папке
        :return:
        '''
        try:
            response = requests.put(f'{self.BASE_URL}/v1/disk/resources',
                                    headers=self.__get_base_headers(),
                                    params={'path': path}
                                    )
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f'Network error while creating folder {path}: {e}')

        status = response.status_code
        if status not in (201, 409):
            raise RuntimeError(f'Создание папки не удалось: {status}: {response.text}')
        return status

    def delete_folder(self, path) -> int:
        try:
            response = requests.delete(f'{self.BASE_URL}/v1/disk/resources',
                                       headers=self.__get_base_headers(),
                                       params={'path': path}
                                       )
        except requests.exceptions.RequestException as e:
            raise RuntimeError(f'Network error while creating folder {path}: {e}')

        status = response.status_code
        if status != 204:
            raise RuntimeError(f'Создание папки не удалось: {status}: {response.text}')
        return status

    def get_info_files(self, path, limit=20):
        '''

        :param limit:
        :param path:
        :return:
        '''
        response = requests.get(f'{self.BASE_URL}/v1/disk/resources',
                                params={'path': path, 'limit': limit, 'fields': '_embedded.items'},
                                headers=self.__get_base_headers())
        response.raise_for_status()
        return response.json()


if __name__ == "__main__":
    token = Config_.yandex_dict_token()
    if YandexDiskClient.request_disk_data(token):
        yandex_disk = YandexDiskClient(token)
        yandex_disk.create_folder('myTest')
