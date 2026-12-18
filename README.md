# Программирование и базы данных

## Python

| Работа | Что реализовано | Тесты |
| --- | --- | ---: |
| [ЛР1. Числа Фибоначчи](programming/lab1_fibonacci) | Итераторы, генераторы и сопрограмма с передачей размера последовательности через `send` | 7 |
| [ЛР2. Декоратор](programming/lab2_decorator) | Загрузка курсов ЦБ РФ и сохранение одного набора данных в JSON, CSV и YAML | 8 |
| [Бинарное дерево](programming/lab_tree) | Вариант 1, построение дерева и сравнение реализаций | 6 |

### Запуск всех тестов

Проверено на Python 3.12. Выполните команды из корня репозитория в Bash или Zsh.

```sh
python3.12 -m venv .venv
source .venv/bin/activate
python -m pip install -r programming/lab2_decorator/requirements.txt
(cd programming/lab1_fibonacci && python -m unittest discover -v)
(cd programming/lab2_decorator && python -m unittest discover -s tests -v)
(cd programming/lab_tree && python -m unittest discover -v)
```

Тесты работают без сети. Для получения новых курсов валют нужен доступ к сайту ЦБ РФ. Примеры запуска отдельных программ приведены в папках работ.

## MySQL

Для каждой работы используйте отдельную учебную базу с пустыми схемами. Скрипты создают таблицы и добавляют данные. Проверки выполнены на MySQL 8.4.13.

* [ЛР2. Модели данных и внешние ключи](databases/lab2)
* [ЛР5. Нормализация базы учёта жёстких дисков](databases/lab5)
