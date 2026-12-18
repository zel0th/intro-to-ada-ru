.. _Intro_Ada_Fixed_Point_Types:

Типы с фиксированной запятой
============================

.. include:: ../../../global.txt

В этой главе мы рассмотрим две категории типов с фиксированной запятой:
:ref:`десятичные <Intro_Ada_Decimal_Fixed_Point_Types>` и
:ref:`обычные (двоичные) <Intro_Ada_Ordinary_Fixed_Point_Types>`.
Кратко познакомившись с каждой из них, мы обсудим некоторые
:ref:`различия между типами с фиксированной и плавающей запятой <Intro_Ada_Fixed_Point_Vs_Floating_Point_Types>`.

.. _Intro_Ada_Decimal_Fixed_Point_Types:

Десятичные типы с фиксированной запятой
---------------------------------------

Мы уже видели, как определять
:ref:`типы с плавающей запятой <Intro_Ada_Floating_Point_Types>`.
Однако для некоторых приложений такие типы не подходят. Например,
погрешность округления при двоичной арифметике бывает неприемлемой,
а на некоторых процессорах нет команд для работы с плавающей запятой.
В языке Ada есть десятичные типы с фиксированной запятой, которые
позволяют программисту указать требуемую десятичную точность
(количество цифр), коэффициент масштабирования (степень десяти) и,
при необходимости, диапазон. Фактически значения такого типа
представляются как целые числа, неявно умноженные на указанную
степень десяти. Это полезно, например, для финансовых приложений.

Синтаксис простого десятичного типа с фиксированной запятой:

.. code-block:: ada

    type <type-name> is
      delta <delta-value> digits <digits-value>;

В этом случае компилятор вычисляет диапазон значений по заданным
:ada:`delta` и :ada:`digits`.

Дельта десятичного типа
^^^^^^^^^^^^^^^^^^^^^^^

Дельта определяет требуемую точность десятичного типа. Например,
чтобы задать два знака после запятой, запишем :ada:`delta 10.0 ** (-2)`
или, что то же самое, :ada:`delta 0.01`. Обе записи верны.

.. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Decimal_Fixed_Point_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Decimal_Fixed_Point_Types is
       type Decimal is
         delta 10.0 ** (-1) digits 3;

       --  Другой вариант:
       --  type Decimal is
       --    delta 0.1 digits 3;
    begin
       Put_Line
         ("The decimal precision of Decimal is "
          & Decimal'Delta'Image);
    end Decimal_Fixed_Point_Types;

В этом примере мы объявляем тип :ada:`Decimal` с точностью до 0,1.
Чтобы вывести значение, задающее точность типа, используем атрибут
:ada:`'Delta`.

.. _Intro_Ada_Decimal_Fixed_Point_Types_Digits:

Число десятичных цифр
^^^^^^^^^^^^^^^^^^^^^

Как и следовало ожидать, параметр :ada:`digits` в объявлении типа
определяет, сколько цифр он позволяет представить. Например, указав
:ada:`digits 3` при единичной дельте, получим значения от -999 до 999.
Вот как это выглядит в программе:

.. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Decimal_Fixed_Point_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Decimal_Fixed_Point_Types is
       type Decimal is
         delta 10.0 ** (0) digits 3;
    begin
       Put_Line ("The minimum value of Decimal is "
                 & Decimal'First'Image);
       Put_Line ("The maximum value of Decimal is "
                 & Decimal'Last'Image);
    end Decimal_Fixed_Point_Types;

В этом примере мы объявляем тип :ada:`Decimal` с диапазоном от -999
до 999. Чтобы вывести нижнюю и верхнюю границы диапазона, используем
атрибуты :ada:`'First` и :ada:`'Last` соответственно.

.. admonition:: Дополнительные сведения

    При запуске программы мы видим, что границы диапазона равны
    -999.0 и 999.0, то есть записаны с десятичной точкой. Строго
    говоря, границы равны -999 и 999, так как мы выбрали дельту 1,0.
    Окончание ``.0`` в выведенных значениях ``-999.0`` и ``999.0``
    указывает лишь на то, что эти значения не относятся к целому типу.
    Оно вовсе не означает, что тип позволяет хранить десятые доли.

    .. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Decimal_Fixed_Point_Type_Precision_Error
        :class: ada-expect-compile-error

        with Ada.Text_IO; use Ada.Text_IO;

        procedure Decimal_Fixed_Point_Types is
           type Decimal is
             delta 10.0 ** (0) digits 3;

           D : Decimal := 0.1;
           --             ^^^
           --  ОШИБКА: тип Decimal не позволяет
           --          представить это число.
        begin
           Put_Line (D'Image);
        end Decimal_Fixed_Point_Types;

    Присвоить переменной :ada:`D` значение 0,1 нельзя, поскольку
    тип :ada:`Decimal` не позволяет представить это число.

.. admonition:: Дополнительные сведения

    Объявление типа :ada:`Decimal`, приведённое выше, напоминает
    следующее объявление типа с плавающей запятой, хотя смысл
    этих объявлений существенно различается:

    .. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Floating_Point_Range_Equivalent

        with Ada.Text_IO; use Ada.Text_IO;

        procedure Decimal_Fixed_Point_Types is
           type Float_999 is
             digits 3
             range -999.0 .. 999.0;
        begin
           Put_Line ("The minimum value of Float_999 is "
                     & Float_999'First'Image);
           Put_Line ("The maximum value of Float_999 is "
                     & Float_999'Last'Image);
        end Decimal_Fixed_Point_Types;

    Диапазон типа :ada:`Float_999` в этом примере примерно такой же,
    как у типа :ada:`Decimal` в предыдущем примере (от -999 до 999).
    Однако между типами с фиксированной и плавающей запятой есть
    :ref:`существенные различия <Intro_Ada_Fixed_Point_Vs_Floating_Point_Types>`,
    поэтому считать эти объявления эквивалентными нельзя.

Дельта и число десятичных цифр
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Если при тех же трёх цифрах (:ada:`digits 3`) задать два знака
после запятой (:ada:`delta 10.0 ** (-2)`), то получим диапазон от -9,99
до 9,99. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Decimal_Fixed_Point_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Decimal_Fixed_Point_Types is
       type Decimal is
         delta 10.0 ** (-2) digits 3;
    begin
       Put_Line ("The minimum value of Decimal is "
                 & Decimal'First'Image);
       Put_Line ("The maximum value of Decimal is "
                 & Decimal'Last'Image);
    end Decimal_Fixed_Point_Types;

Как и ожидалось, диапазон объявленного здесь типа :ada:`Decimal`
составляет от -9,99 до 9,99.

.. raw:: latex

    \newpage

Требования к дельте
^^^^^^^^^^^^^^^^^^^

В объявлении десятичного типа с фиксированной запятой значение
выражения после :ada:`delta` должно быть степенью десяти. Иначе
при компиляции возникнет ошибка. Например:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Decimal_Fixed_Point_Type_Error
    :class: ada-expect-compile-error

    package Decimal_Fixed_Point_Type_Error is

       type Decimal_Error_1 is
         delta 2.0 ** (-1) digits 3;
       --      ^^^^^^^^^^^
       --  ОШИБКА: не степень десяти

       type Decimal_Error_2 is
         delta 0.125 digits 3;
       --      ^^^^^
       --  ОШИБКА: не степень десяти

    end Decimal_Fixed_Point_Type_Error;

Оба объявления типов (:ada:`Decimal_Error_1` и :ada:`Decimal_Error_2`)
ошибочны, поскольку ни в одном из них дельта не равна степени десяти.

.. _Intro_Ada_Ordinary_Fixed_Point_Types:

Обычные типы с фиксированной запятой
------------------------------------

Обычные типы с фиксированной запятой похожи на десятичные тем,
что их значения, по сути, являются масштабированными целыми числами.
Разница между ними заключается в коэффициенте масштабирования.
Для десятичного типа с фиксированной запятой этот коэффициент
явно задаётся дельтой (:ada:`delta`) и всегда равен степени десяти.
Для обычного типа с фиксированной запятой значение :ada:`delta`
не обязано быть степенью десяти. Основание степени можно выбрать
произвольно.

.. admonition:: Дополнительные сведения

    Для машинного представления обычного типа с фиксированной запятой
    компилятор выбирает коэффициент масштабирования на основе значения
    :ada:`delta`, указанного при объявлении типа. По умолчанию он
    выбирает степень двойки, даже если сама дельта не является степенью
    двойки. Поэтому обычные типы с фиксированной запятой иногда называют
    двоичными типами с фиксированной запятой.

Синтаксис обычного типа с фиксированной запятой:

.. code-block:: ada

    type <type-name> is
      delta <delta-value>
      range <lower-bound> .. <upper-bound>;

Например, определим обычный тип с фиксированной запятой
:ada:`T_Inv_Trig` для вычисления обратных тригонометрических функций:

.. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Custom_Fixed_Point_Range

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Numerics; use Ada.Numerics;

    procedure Custom_Fixed_Point_Range is
       type T_Inv_Trig is
         delta 0.0005
         range -Pi / 2.0 .. Pi / 2.0;
    begin
       Put_Line ("Delta    value of T_Inv_Trig: "
                 & T_Inv_Trig'Image
                     (T_Inv_Trig'Delta));
       Put_Line ("Minimum  value of T_Inv_Trig: "
                 & T_Inv_Trig'Image
                     (T_Inv_Trig'First));
       Put_Line ("Maximum  value of T_Inv_Trig: "
                 & T_Inv_Trig'Image
                     (T_Inv_Trig'Last));
    end Custom_Fixed_Point_Range;

В этом примере мы определяем тип :ada:`T_Inv_Trig` с диапазоном
от -π/2 до π/2 и дельтой 0,0005. Обратите внимание, что такая
дельта не является степенью ни десяти, ни двойки. Её значение
равно :ada:`2000.0 ** (-1)`.

.. _Intro_Ada_Fixed_Point_Vs_Floating_Point_Types:

Сравнение типов с фиксированной и плавающей запятой
---------------------------------------------------

Главное отличие типов с фиксированной запятой от типов с плавающей
запятой состоит в отсутствии показателя степени. Это сказывается на
вычислениях с малыми числами. Число, которое ещё представимо в формате
с плавающей запятой, в формате с фиксированной запятой способно просто
*исчезнуть*, то есть обратиться в нуль. Сравним на примере десятичный
тип :ada:`Decimal` и тип с плавающей запятой :ada:`Float_32`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Fixed_Point_Types.Decimal_Vs_Floating_Point_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Decimal_Vs_Floating_Point_Types is
       type Decimal is
         delta 10.0 ** (-2) digits 9;

       type Float_32 is
         digits 6
         range -9999999.99 .. 9999999.99;

       D : Decimal  := 0.01;
       F : Float_32 := 0.01;
    begin
       Put_Line ("D = " &
                 D'Image);
       Put_Line ("F = " &
                 F'Image);

       D := D / 2.0;
       --   ^^^^^^^
       --  Результат равен нулю.

       F := F / 2.0;
       --   ^^^^^^^
       --  Меньшее значение
       --  представляется за счёт
       --  изменения показателя степени.

       Put_Line ("D = " &
                 D'Image);
       Put_Line ("F = " &
                 F'Image);
    end Decimal_Vs_Floating_Point_Types;

В этом примере оба типа занимают примерно одинаковый объём памяти
и имеют примерно одинаковый диапазон значений. Однако результаты
деления на два различны. В переменной :ada:`F` мы получаем ожидаемое
значение 0,005, а в :ada:`D` |mdash| нуль. Дело в том, что точности
десятичного типа :ada:`Decimal` недостаточно для представления числа
0,005. В случае :ada:`F` для деления на два достаточно изменить
показатель степени.

Такая потеря точности на первый взгляд кажется недостатком типов
с фиксированной запятой. Однако для некоторых алгоритмов и областей
применения требуется именно такое поведение. Как мы уже говорили
в начале главы, десятичные типы удобны для финансовых приложений,
где вычисления с плавающей запятой порой приводят к непредсказуемым
или нежелательным результатам.

Другое важное различие состоит в том, как операции с фиксированной
запятой преобразуются в машинные команды. В большинстве случаев
процессор выполняет их с помощью целочисленных регистров и команд.
По сути, компилятор представляет типы с фиксированной запятой
целыми типами, но применяет несколько иные правила вычислений.
Это даёт преимущество в некоторых встраиваемых системах, где блока
вычислений с плавающей запятой либо нет, либо его использование
требует больше тактов процессора или энергии. Для таких систем стоит
рассмотреть возможность применения типов с фиксированной запятой.
