"""Курсы Банка России и композиция декораторов сериализации."""
from abc import ABC, abstractmethod
import argparse
import csv
from decimal import Decimal, InvalidOperation
from io import StringIO
import json
from pathlib import Path
from typing import Callable, TypedDict
from urllib.error import URLError
from urllib.request import urlopen
from xml.etree import ElementTree

import yaml

URL = 'https://www.cbr.ru/scripts/XML_daily.asp'


class Rate(TypedDict):
    """Цена в рублях за указанное количество единиц валюты."""

    id: str
    code: str
    name: str
    nominal: int
    value: str


class Rates(TypedDict):
    """Дата действия курсов и список валют."""

    date: str
    rates: list[Rate]


class CurrencyError(ValueError):
    """Ошибка получения или разбора ответа ЦБ."""


def fetch_xml() -> bytes:
    """Получить официальный XML с ограничением времени ожидания."""
    try:
        with urlopen(URL, timeout=20) as response:
            return response.read()
    except (URLError, OSError) as error:
        raise CurrencyError(f'Не удалось получить курсы: {error}') from error


class Component(ABC):
    """Общий интерфейс базового объекта и всех обёрток."""

    @abstractmethod
    def operation(self) -> Rates | str:
        """Вернуть данные в формате конкретного компонента."""

    @abstractmethod
    def decode(self, value: Rates | str) -> Rates:
        """Восстановить общую структуру из собственного формата."""

    def as_dict(self) -> Rates:
        """Выполнить операцию и привести результат к общей структуре."""
        return self.decode(self.operation())


class ConcreteComponent(Component):
    """Загрузить XML и вернуть словарь, совместимый с JSON."""

    def __init__(self, loader: Callable[[], bytes] = fetch_xml) -> None:
        self.loader = loader

    def operation(self) -> Rates:
        """Разобрать XML, сохранив точность цены и номинал валюты."""
        payload = self.loader()
        try:
            root = ElementTree.fromstring(payload)
            if root.tag != 'ValCurs' or not root.attrib.get('Date'):
                raise ValueError('Ожидался ValCurs с датой')
            rates: list[Rate] = []
            for item in root.findall('Valute'):
                nominal = int(item.findtext('Nominal', ''))
                value = Decimal(item.findtext('Value', '').replace(',', '.'))
                if nominal <= 0 or not value.is_finite() or value <= 0:
                    raise ValueError('Некорректные номинал или цена')
                code = item.findtext('CharCode', '')
                name = item.findtext('Name', '')
                if not code or not name:
                    raise ValueError('Отсутствуют код или название')
                rates.append(Rate(id=item.attrib['ID'], code=code,
                                  name=name, nominal=nominal,
                                  value=str(value)))
            if not rates:
                raise ValueError('Список валют пуст')
            return Rates(date=root.attrib['Date'], rates=rates)
        except (ElementTree.ParseError, ValueError, KeyError,
                InvalidOperation) as error:
            raise CurrencyError(f'Некорректный ответ ЦБ: {error}') from error

    def decode(self, value: Rates | str) -> Rates:
        """Исходный компонент уже возвращает словарь."""
        if isinstance(value, str):
            raise TypeError('Ожидался словарь')
        return value


class Decorator(Component):
    """Обёртка, которая хранит компонент и сохраняет свой результат."""

    def __init__(self, component: Component) -> None:
        self._component = component

    @property
    def component(self) -> Component:
        """Вернуть обёрнутый компонент."""
        return self._component

    @abstractmethod
    def operation(self) -> str:
        """Преобразовать результат вложенного компонента в текст."""

    def save(self, path: str | Path) -> None:
        """Записать свой формат в UTF-8; ошибки файлов передать вызывающему."""
        Path(path).write_text(self.operation(), encoding='utf-8')


class JsonDecorator(Decorator):
    """Представить курсы в JSON."""

    def operation(self) -> str:
        """Сериализовать данные вложенного компонента."""
        return json.dumps(self.component.as_dict(), ensure_ascii=False,
                          indent=2)

    def decode(self, value: Rates | str) -> Rates:
        """Восстановить словарь из собственного JSON."""
        return json.loads(value)


class YamlDecorator(Decorator):
    """Представить курсы в YAML."""

    def operation(self) -> str:
        """Сериализовать данные с сохранением русских букв."""
        return yaml.safe_dump(self.component.as_dict(), allow_unicode=True,
                              sort_keys=False)

    def decode(self, value: Rates | str) -> Rates:
        """Безопасно прочитать собственный YAML."""
        return yaml.safe_load(value)


class CsvDecorator(Decorator):
    """Представить каждую валюту отдельной строкой CSV."""

    def operation(self) -> str:
        """Повторить дату в каждой строке для обратимого преобразования."""
        data = self.component.as_dict()
        stream = StringIO(newline='')
        writer = csv.DictWriter(stream, fieldnames=[
            'date', 'id', 'code', 'name', 'nominal', 'value'])
        writer.writeheader()
        for rate in data['rates']:
            writer.writerow({'date': data['date'], **rate})
        return stream.getvalue()

    def decode(self, value: Rates | str) -> Rates:
        """Восстановить целочисленный номинал после чтения CSV."""
        rows = list(csv.DictReader(StringIO(value)))
        rates = [Rate(id=row['id'], code=row['code'], name=row['name'],
                      nominal=int(row['nominal']), value=row['value'])
                 for row in rows]
        return Rates(date=rows[0]['date'], rates=rates)


# Имена из исходного учебного шаблона.
ConcreteDecoratorA = JsonDecorator
ConcreteDecoratorB = CsvDecorator


def client_code(component: Component) -> None:
    """Клиент использует только общий интерфейс."""
    print(component.operation())


def main() -> None:
    """Сохранить три формата, используя единственный сетевой запрос."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('results'))
    args = parser.parse_args()
    try:
        data = ConcreteComponent().operation()
        # Повторные операции используют один снимок ответа ЦБ.

        class Snapshot(ConcreteComponent):
            """Компонент с уже загруженным набором курсов."""

            def operation(self) -> Rates:
                """Вернуть снимок без повторного запроса."""
                return data

        simple = Snapshot()
        args.output.mkdir(parents=True, exist_ok=True)
        decorator1 = JsonDecorator(simple)
        decorator2 = CsvDecorator(decorator1)
        for obj, suffix in ((decorator1, 'json'),
                            (YamlDecorator(decorator1), 'yaml'),
                            (decorator2, 'csv')):
            obj.save(args.output / f'rates.{suffix}')
        print(f"Дата: {data['date']}; валют: {len(data['rates'])}")
        print(f'Файлы сохранены: {args.output.resolve()}')
    except (CurrencyError, OSError) as error:
        parser.exit(1, f'Ошибка: {error}\n')


if __name__ == '__main__':
    main()
