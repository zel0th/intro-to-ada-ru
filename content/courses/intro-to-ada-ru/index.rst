:prev_state: False
:next_state: False

.. _Intro_Ada_Course_Index:

Введение в язык программирования Ada
====================================

.. include:: ../../global.txt

.. only:: no_hidden_books

    .. meta::
        :robots: noindex, nofollow

    .. warning::

        Эта версия сайта содержит неопубликованные материалы.

.. only:: builder_epub

    Версия |release|

    |today|

.. only:: builder_latex or builder_epub

    .. container:: content-copyright

        Copyright © 2018 |ndash| 2024, AdaCore

        Книга распространяется по лицензии
        `CC BY-SA 4.0 <https://creativecommons.org/licenses/by-sa/4.0/deed.ru>`_.
        Вы вправе копировать, распространять и перерабатывать материал в любых
        целях, в том числе коммерческих. Укажите авторов, дайте ссылку на
        лицензию и отметьте внесённые изменения. Свои производные работы
        распространяйте на условиях той же лицензии.

        .. image:: ../../images/ccheart_black.png
            :width: 108pt

.. container:: content-description

    Этот курс познакомит вас с основами языка Ada. Мы предполагаем, что вы
    уже знакомы с основными приёмами программирования, и покажем, как
    применять их в Ada.

    Авторы книги |mdash| Рафаэль Амьяр и Густаво А. Хоффман.
    Рецензент |mdash| Ричард Кеннер.

    В основу издания положены `учебник AdaCore <https://learn.adacore.com/courses/intro-to-ada/index.html>`_
    и `русский перевод Максима Резника <https://github.com/reznikmm/learn/tree/ru/content/courses/intro-to-ada-ru>`_
    2022 года. В декабре 2026 года перевод отредактирован и дополнен по
    актуальным исходникам. Переведены также пояснения в примерах программ.

    .. note::

        В примерах мы ограничили длину строки 50 символами, чтобы код было
        удобно читать на небольших экранах. Отсюда и необычное оформление.
        Например, вызов :ada:`Put_Line` вместо одной строки занимает две

        .. code-block:: ada

            Put_Line
              (" is in the northeast quadrant");

        или даже три.

        .. code-block:: ada

             Put_Line ("  (X => "
                       & Integer'Image (P.X)
                       & ")");

        В обычных программах на Ada под строку отводят не менее 79 позиций.
        Поэтому не стоит брать оформление примеров из этой книги за образец.

    .. only:: builder_latex or builder_epub

        .. note::

            Под каждым примером приведены имя проекта и контрольная сумма
            MD5. Вместе они однозначно определяют вариант примера.

            Все проекты собраны в `архиве примеров русского издания <https://github.com/zel0th/intro-to-ada-ru/raw/main/intro-to-ada-ru-examples.zip>`_.
            Чтобы найти пример в архиве, замените точки в имени проекта
            разделителями каталогов и добавьте контрольную сумму. Например,
            для первого листинга указаны следующие данные.

            - Проект: Courses.Intro_To_Ada.Imperative_Language.Greet

            - MD5: 5de9ceb18cd1d21413a2781c54055e97

            Этому примеру соответствует каталог
            :file:`projects/Courses/Intro_To_Ada/Imperative_Language/Greet/5de9ceb18cd1d21413a2781c54055e97/`.

            Чтобы запустить пример, выполните следующие действия.

            1. Распакуйте архив.
            2. Перейдите в каталог примера.
            3. Откройте проект в GNAT Studio.
            4. Соберите проект или скомпилируйте его исходные файлы.
            5. Запустите программу, если в проекте есть главная процедура.

.. only:: builder_html

    .. container:: ebook-download

        `Скачать PDF <https://github.com/zel0th/intro-to-ada-ru/raw/main/intro-to-ada-ru-2026.pdf>`_

.. toctree::
    :maxdepth: 4
    :caption: Содержание

    Введение <chapters/introduction>
    Императивное программирование <chapters/imperative_language>
    Подпрограммы <chapters/subprograms>
    Модульное программирование <chapters/modular_programming>
    Язык со строгой типизацией <chapters/strongly_typed_language>
    Записи <chapters/records>
    Массивы <chapters/arrays>
    Подробнее о типах <chapters/more_about_types>
    Ссылочные типы (указатели) <chapters/access_types>
    Подробнее о записях <chapters/more_about_records>
    Типы с фиксированной запятой <chapters/fixed_point_types>
    Изоляция <chapters/privacy>
    Настраиваемые модули <chapters/generics>
    Исключения <chapters/exceptions>
    Задачность <chapters/tasking>
    Контрактное проектирование <chapters/contracts>
    Взаимодействие с языком C <chapters/interfacing_with_c>
    Объектно-ориентированное программирование <chapters/object_oriented_programming>
    Стандартная библиотека: Контейнеры <chapters/standard_library_containers>
    Стандартная библиотека: Дата и время <chapters/standard_library_dates_times>
    Стандартная библиотека: Строки <chapters/standard_library_strings>
    Стандартная библиотека: Файлы и потоки <chapters/standard_library_files_streams>
    Стандартная библиотека: Численные методы <chapters/standard_library_numerics>
    Приложения <chapters/appendices>
