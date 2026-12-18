"""Автономные тесты компонента и каждого формата."""
import json
from pathlib import Path
import unittest
from unittest.mock import patch
from urllib.error import URLError
from main import (Component, ConcreteComponent, JsonDecorator,
                  YamlDecorator, CsvDecorator, CurrencyError)

XML = (b'<ValCurs Date="08.11.2026">'
       b'<Valute ID="R1"><NumCode>392</NumCode>'
       b'<CharCode>JPY</CharCode><Nominal>100</Nominal>'
       b'<Name>Yen</Name><Value>52,1234</Value></Valute></ValCurs>')


class ComponentTests(unittest.TestCase):
    """Проверить разбор и ошибки источника."""

    def test_parse(self) -> None:
        data = ConcreteComponent(lambda: XML).operation()
        self.assertEqual(data['date'], '08.11.2026')
        self.assertEqual(data['rates'][0]['nominal'], 100)
        self.assertEqual(data['rates'][0]['value'], '52.1234')

    def test_errors(self) -> None:
        for body in (b'broken', b'<wrong/>',
                     b'<ValCurs Date="08.11.2026"/>',
                     XML.replace(b'52,1234', b'NaN'),
                     XML.replace(b'<Nominal>100', b'<Nominal>0')):
            with self.subTest(body=body), self.assertRaises(CurrencyError):
                ConcreteComponent(lambda: body).operation()
        with patch('main.urlopen', side_effect=URLError('offline')):
            with self.assertRaises(CurrencyError):
                ConcreteComponent().operation()
        with self.assertRaises(TypeError):
            Component()


class FormatTests(unittest.TestCase):
    """Два отдельных теста на каждый декоратор."""

    def setUp(self) -> None:
        self.base = ConcreteComponent(lambda: XML)

    def test_json_content(self) -> None:
        self.assertEqual(json.loads(JsonDecorator(
            self.base).operation()), self.base.operation())

    def test_json_file(self) -> None:
        self.check_file(JsonDecorator(self.base), 'json')

    def test_yaml_content(self) -> None:
        obj = YamlDecorator(JsonDecorator(self.base))
        self.assertEqual(obj.as_dict(), self.base.operation())
        self.assertIn('rates:', obj.operation())

    def test_yaml_file(self) -> None:
        self.check_file(YamlDecorator(self.base), 'yaml')

    def test_csv_content(self) -> None:
        obj = CsvDecorator(YamlDecorator(JsonDecorator(self.base)))
        self.assertEqual(obj.as_dict(), self.base.operation())
        self.assertTrue(obj.operation().startswith('date,id,'))

    def test_csv_file(self) -> None:
        self.check_file(CsvDecorator(self.base), 'csv')

    def check_file(self, obj: Component, suffix: str) -> None:
        """Проверить roundtrip и ошибку отсутствующей папки."""
        path = Path('.test-work') / f'roundtrip.{suffix}'
        path.parent.mkdir(exist_ok=True)
        obj.save(path)
        self.assertEqual(obj.decode(path.read_text(
            encoding='utf-8')), self.base.operation())
        with self.assertRaises(OSError):
            obj.save(path.parent / 'missing' / f'file.{suffix}')


if __name__ == '__main__':
    unittest.main()
