Язык со строгой типизацией
==========================

.. include:: ../../../global.txt

Ada |mdash| язык со строгой типизацией. В этом отношении он удивительно
современен. При разработке языков программирования всё чаще выбирают строгую
статическую типизацию. Этому способствуют развитие функционального
программирования со статической типизацией, активные исследования в области
систем типов и успешное применение на практике многих языков со строгой
типизацией.

.. _Intro_Ada_What_Is_A_Type:

Что такое тип?
--------------

В статически типизированных языках типы используются главным образом на этапе
*компиляции*. С их помощью обеспечивают соблюдение инвариантов программы.
Инварианты |mdash| это свойства, которые должны сохраняться для всех
переменных данного типа. Например, проверка инвариантов гарантирует, что
переменные не примут недопустимых значений.

Тип используется для описания *объектов*, с которыми работает программа.
Объект |mdash| это переменная или константа. Разделив объекты на группы по
тому, какие операции над ними разрешены, легче судить о корректности их
значений.

.. _Intro_Ada_Integers:

Целочисленные типы
------------------

В Ada удобно определять собственные целочисленные типы исходя из требований
программы. Для этого достаточно
указать нужный диапазон значений. Тот же механизм лежит в основе
предопределённых целочисленных типов. В отличие от большинства языков,
встроенным типам здесь не нужны никакие «магические» свойства.
Это довольно изящное решение.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Integer_Type_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Integer_Type_Example is
       --  Объявляем целочисленный тип со знаком
       --  и задаём границы
       type My_Int is range -1 .. 20;
       --                         ^ Верхняя граница
       --                   ^ Нижняя граница

       --  Как и переменные, типы объявляют
       --  только в области объявлений
    begin
       for I in My_Int loop
          Put_Line (My_Int'Image (I));
          --              ^ Атрибут 'Image
          --                преобразует значение
          --                в строку
       end loop;
    end Integer_Type_Example;

В этом примере показано, как объявить целочисленный тип со знаком и как его
использовать.

Объявление типа в Ada начинается с ключевого слова :ada:`type` (за исключением
:ref:`задачных типов <Intro_Ada_Task_Types>`). За именем типа в нашем примере
следует диапазон, похожий на те, что мы использовали в циклах :ada:`for`. Он
задаёт нижнюю и верхнюю границы типа. Любое целое число от нижней до верхней
границы включительно является допустимым значением этого типа.

.. admonition:: Целочисленные типы Ada

    В Ada целочисленный тип задаётся диапазоном значений. Компилятор сам
    выбирает наиболее подходящее машинное представление.

Обратите внимание на выражение :ada:`My_Int'Image (I)`. Запись вида
:ada:`Name'Attribute (optional params)` в Ada служит для обращения к атрибуту.
Атрибут |mdash| это встроенная операция над типом, значением или другой
программной сущностью. Перед именем атрибута ставится символ :ada:`'`
(апостроф из набора ASCII).

В Ada есть несколько встроенных типов. Один из них |mdash| :ada:`Integer`. Вот
как он мог бы быть определён для типичного процессора:

.. code-block:: ada

    type Integer is
      range -(2 ** 31) .. +(2 ** 31 - 1);

Знак :ada:`**` обозначает возведение в степень. Следовательно, наименьшее
допустимое значение типа :ada:`Integer` здесь равно -2\ :sup:`31`, а
наибольшее равно 2\ :sup:`31` - 1.

Ada не регламентирует диапазон встроенного типа :ada:`Integer`. Реализация для
16-разрядного процессора, вероятно, выберет диапазон от -2\ :sup:`15` до
2\ :sup:`15` - 1.

Семантика операций
~~~~~~~~~~~~~~~~~~

В отличие от ряда других языков, Ada требует проверять операции над целыми
числами на переполнение.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Overflow_Check
    :class: ada-run-expect-failure

    procedure Main is
       A : Integer := Integer'Last;
       B : Integer;
    begin
       B := A + 5;
       --  Из-за переполнения при выполнении
       --  этой операции возникнет исключение
    end Main;

Различают два вида переполнения:

*  Переполнение на уровне машины возникает, когда результат операции выходит
   за пределы машинного представления значений данного типа.

*  Переполнение на уровне типа возникает, когда результат операции выходит за
   границы диапазона, заданного для этого типа.

Переполнение на уровне машины всегда приводит к возбуждению исключения.
Диапазон типа из соображений эффективности проверяется лишь в определённых
точках программы, например при присваивании:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Overflow_Check_2

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
       type My_Int is range 1 .. 20;
       A : My_Int := 12;
       B : My_Int := 15;
       M : My_Int := (A + B) / 2;
       --  Переполнения нет. Диапазон проверяется
       --  лишь в определённых точках
    begin
       for I in 1 .. M loop
          Put_Line ("Hello, World!");
       end loop;
       --  Тело цикла выполнилось 13 раз
    end Main;

Как видно из примера, промежуточный результат может выходить за пределы
диапазона типа. Если в точке проверки итоговое значение укладывается в этот
диапазон, исключение не возникает.

.. _Intro_Ada_Unsigned_Types:

Беззнаковые типы
----------------

Ada также поддерживает целочисленные типы без знака. В Ada они называются
*модульными* типами. Такое название связано с тем, что результат вычисления
автоматически приводится по модулю.

Если модуль соответствует разрядности машины, например равен 2\ :sup:`32`,
поведение совпадает с наиболее распространённой реализацией беззнаковых типов.
Преимущество Ada в том, что модуль может быть и произвольным:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Unsigned_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
       type Mod_Int is mod 2 ** 5;
       --              ^ Диапазон 0 .. 31

       A : constant Mod_Int := 20;
       B : constant Mod_Int := 15;

       M : constant Mod_Int := A + B;
       --  Переполнения нет
       --  M = (20 + 15) mod 32 = 3
    begin
       for I in 1 .. M loop
          Put_Line ("Hello, World!");
       end loop;
    end Main;

В Ada такое циклическое поведение гарантировано спецификацией языка. В отличие
от C и C++, здесь можно полагаться на него в переносимом коде даже для
модулей, отличных от степеней двойки. Произвольный выбор модуля особенно
удобен при реализации некоторых алгоритмов и структур данных, таких как
:wikipedia:`кольцевые буферы <Circular_buffer>`.

.. _Intro_Ada_Enum_Types:

Перечисления
------------

Ещё одна особенность системы типов Ada |mdash| перечислимые типы. В отличие от
перечислений в C, значения перечислимых типов в Ada *не* являются целыми
числами. Каждый новый перечислимый тип несовместим с другими перечислимыми
типами. Перечислимые типы входят в более широкое семейство дискретных типов.
Позднее мы рассмотрим, где это пригодится. С одним из таких случаев мы уже
встречались |mdash| это оператор :ada:`case`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Enumeration_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Enumeration_Example is
       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);
       --  Перечислимый тип
    begin
       for I in Days loop
          case I is
             when Saturday .. Sunday =>
                Put_Line ("Week end!");

             when Monday .. Friday =>
                Put_Line ("Hello on "
                          & Days'Image (I));
                --  Атрибут 'Image работает
                --  и для перечислений
          end case;
       end loop;
    end Enumeration_Example;

Возможности перечислимых типов настолько широки, что в Ada, в отличие от
большинства языков, даже стандартный логический тип определён как
перечисление:

.. code-block:: ada

    type Boolean is (False, True);

Как упоминалось ранее, каждый «встроенный» тип в Ada определяется с помощью
средств, доступных и программисту.

.. _Intro_Ada_Floating_Point_Types:

Типы с плавающей запятой
------------------------

Основные свойства
~~~~~~~~~~~~~~~~~

Как и большинство языков, Ada поддерживает типы с плавающей запятой. Наиболее
часто используемый тип с плавающей запятой |mdash| :ada:`Float`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Floating_Point_Demo

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Floating_Point_Demo is
       A : constant Float := 2.5;
    begin
       Put_Line ("The value of A is "
                 & Float'Image (A));
    end Floating_Point_Demo;

Приложение отобразит :ada:`2.5` как значение :ada:`A`.

Язык Ada не регламентирует точность типа :ada:`Float` (число десятичных цифр в
мантиссе). На типичной 32-разрядной машине она составляет шесть цифр.

Доступны все привычные операции над числами с плавающей запятой, включая
вычисление абсолютного значения и возведение в степень. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Floating_Point_Operations

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Floating_Point_Operations is
       A : Float := 2.5;
    begin
       A := abs (A - 4.5);
       Put_Line ("The value of A is "
                 & Float'Image (A));

       A := A ** 2 + 1.0;
       Put_Line ("The value of A is "
                 & Float'Image (A));
    end Floating_Point_Operations;

После первой операции значение :ada:`A` равно :ada:`2.0`, после второй |mdash|
:ada:`5.0`.

В дополнение к :ada:`Float` реализация Ada может предлагать типы с более
высокой точностью, такие как :ada:`Long_Float` и :ada:`Long_Long_Float`. Как и
для :ada:`Float`, стандарт не указывает их точную разрядность. Он гарантирует,
например, что точность :ada:`Long_Float` не ниже точности :ada:`Float`. Чтобы
обеспечить заданную точность, достаточно определить собственный тип с
плавающей запятой, как показано в следующем разделе.

Точность типов с плавающей запятой
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

В Ada при определении типа с плавающей запятой вы можете указать требуемую
точность в десятичных цифрах. Операции над значениями этого типа будут
выполняться как минимум с заданной точностью. Вот синтаксис простого
объявления типа с плавающей запятой:

.. code-block:: ada

    type T is digits <number_of_decimal_digits>;

Компилятор выберет представление с плавающей запятой, поддерживающее
требуемую точность. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Custom_Floating_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Custom_Floating_Types is
       type T3  is digits 3;
       type T15 is digits 15;
       type T18 is digits 18;
    begin
       Put_Line ("T3  requires "
                 & Integer'Image (T3'Size)
                 & " bits");
       Put_Line ("T15 requires "
                 & Integer'Image (T15'Size)
                 & " bits");
       Put_Line ("T18 requires "
                 & Integer'Image (T18'Size)
                 & " bits");
    end Custom_Floating_Types;

В этом примере атрибут :ada:`'Size` возвращает число битов, отведённых для
указанного типа данных. Запустив программу, мы увидим, что компилятор выделяет
32 бита для :ada:`T3`, 64 бита для :ada:`T15` и 128 битов для :ada:`T18`. Сюда
входят и мантисса, и порядок.

Число цифр, указанное при объявлении типа, влияет и на формат вывода значений
с плавающей запятой. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Display_Custom_Floating_Types

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Display_Custom_Floating_Types is
       type T3  is digits 3;
       type T18 is digits 18;

       C1 : constant := 1.0e-4;

       A : constant T3  := 1.0 + C1;
       B : constant T18 := 1.0 + C1;
    begin
       Put_Line ("The value of A is "
                 & T3'Image (A));
       Put_Line ("The value of B is "
                 & T18'Image (B));
    end Display_Custom_Floating_Types;

Как и ожидалось, программа выводит значения с заданной точностью (1.00E+00 и
1.00010000000000000E+00).

Диапазон значений для типов с плавающей запятой
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

В дополнение к точности для типа с плавающей запятой можно также
задать диапазон. Синтаксис аналогичен записи для целочисленных
типов данных |mdash| с использованием ключевого слова :ada:`range`.
В этом простом примере создается новый тип с плавающей запятой на
основе типа :ada:`Float` с диапазоном от :ada:`-1.0` до :ada:`1.0`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Floating_Point_Range

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Floating_Point_Range is
       type T_Norm  is new Float range -1.0 .. 1.0;
       A  : T_Norm;
    begin
       A := 1.0;
       Put_Line ("The value of A is "
                 & T_Norm'Image (A));
    end Floating_Point_Range;

Программа должна следить за тем, чтобы значения переменных этого типа
оставались в заданном диапазоне. Выход за его пределы приводит к исключению. В
этом примере при присваивании значения :ada:`2.0` переменной :ada:`A`
возбуждается исключение :ada:`Constraint_Error`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Floating_Point_Range_Exception
    :class: ada-run-expect-failure

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Floating_Point_Range_Exception is
       type T_Norm  is new Float range -1.0 .. 1.0;
       A  : T_Norm;
    begin
       A := 2.0;
       Put_Line ("The value of A is "
                 & T_Norm'Image (A));
    end Floating_Point_Range_Exception;

Диапазоны также могут быть заданы для пользовательских типов с
плавающей запятой. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Custom_Range_Types

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Numerics; use Ada.Numerics;

    procedure Custom_Range_Types is
       type T6_Inv_Trig  is
         digits 6 range -Pi / 2.0 .. Pi / 2.0;
    begin
       null;
    end Custom_Range_Types;

В этом примере мы определяем тип :ada:`T6_Inv_Trig` с диапазоном от -π / 2 до
π / 2 и точностью не менее шести цифр. Константа :ada:`Pi` определена в
стандартном пакете :ada:`Ada.Numerics`.

Строгая типизация
-----------------

Как отмечалось ранее, Ada |mdash| язык со строгой типизацией. Разные типы
одного семейства несовместимы между собой. Присвоить значение одного типа
переменной другого типа нельзя. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Imperial_Metric_Error
    :class: ada-expect-compile-error

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Illegal_Example is
       --  Два разных типа с плавающей запятой
       type Meters is new Float;
       type Miles  is new Float;

       Dist_Imperial : Miles;

       --  Объявляем константу
       Dist_Metric : constant Meters := 1000.0;
    begin
       --  Ошибка: типы несовместимы
       Dist_Imperial := Dist_Metric * 621.371e-6;
       Put_Line (Miles'Image (Dist_Imperial));
    end Illegal_Example;

.. _Intro_Ada_Type_Conversion:

Поэтому выражения, в которых смешиваются разные типы, например :ada:`2 * 3.0`,
в общем случае приводят к ошибке компиляции. В языках вроде C или Python такие
выражения допустимы благодаря неявным преобразованиям типов. В Ada
преобразования необходимо указывать явно:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Imperial_Metric

    with Ada.Text_IO; use Ada.Text_IO;
    procedure Conv is
       type Meters is new Float;
       type Miles is new Float;
       Dist_Imperial : Miles;
       Dist_Metric : constant Meters := 1000.0;
    begin
       Dist_Imperial :=
         Miles (Dist_Metric) * 621.371e-6;
       --  ^^^^^^^^^^^^^^^^^
       --    Преобразуем Meters в Miles
       --    Теперь код корректен

       Put_Line (Miles'Image (Dist_Imperial));
    end Conv;

Вряд ли нам захочется каждый раз заново писать код перевода метров в мили. В
таких случаях в Ada принято вместе с типами объявлять функции преобразования.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Imperial_Metric_Func

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Conv is
       type Meters is new Float;
       type Miles  is new Float;

       --  В отличие от процедуры, функция
       --  возвращает значение
       function To_Miles (M : Meters) return Miles is
       --                             ^ Тип результата
       begin
          return Miles (M) * 621.371e-6;
       end To_Miles;

       Dist_Imperial : Miles;
       Dist_Metric   : constant Meters := 1000.0;
    begin
       Dist_Imperial := To_Miles (Dist_Metric);
       Put_Line (Miles'Image (Dist_Imperial));
    end Conv;

Если вы много занимаетесь численными расчётами, необходимость явно указывать
преобразования типов поначалу покажется обременительной. Зато вы уверены, что
никаких неявных преобразований не произойдёт, и это помогает избежать ряда
трудноуловимых ошибок.

.. admonition:: В других языках

    Например, в C правила неявного преобразования типов не всегда очевидны. В
    Ada поведение кода прямо следует из того, что написал программист.
    Рассмотрим пример на C:

    .. code-block:: c

        int a = 3, b = 2;
        float f = a / b;

    Этот код успешно компилируется, но значение :c:`f` будет равно 1.0 вместо
    1.5. Дело в том, что компилятор выполнит целочисленное деление. Его
    результат при делении трёх на два равен единице. Программист должен
    учитывать правила преобразования данных и явно привести операнд к нужному
    типу:

    .. code-block:: c

        int a = 3, b = 2;
        float f = (float)a / b;

    В исправленном примере компилятор перед делением преобразует оба значения
    в числа с плавающей запятой. Теперь мы получим ожидаемый результат.

    Пример очень прост, и опытный программист на C наверняка заметит ошибку и
    исправит её вовремя. В сложной программе объявление типа не всегда перед
    глазами, например при обращении к полям структуры :c:`struct`. В такой
    ситуации легко пропустить ошибку, а найти её потом гораздо труднее.

    Компилятор Ada отклонит код, в котором без явного преобразования
    смешиваются целочисленные переменные и переменные с плавающей запятой.
    Следующий вариант ошибочного примера на C, переписанный на Ada, не
    скомпилируется:

    .. code:: ada compile_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Implicit_Cast
        :class: ada-expect-compile-error

        procedure Main is
           A : Integer := 3;
           B : Integer := 2;
           F : Float;
        begin
           F := A / B;
        end Main;

    Для успешной компиляции строку с ошибкой нужно заменить на
    :ada:`F := Float (A) / Float (B);`.

Строгая типизация Ada помогает обеспечить соблюдение инвариантов программы.
Например, поскольку мили и метры представлены двумя разными типами, вы не
сможете случайно использовать значение одного типа вместо другого.

Производные типы
----------------

В Ada можно создавать новые типы на основе существующих. Новый тип наследует
свойства исходного, но с точки зрения правил строгой типизации это
самостоятельный тип.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Derived_Types
    :class: ada-expect-compile-error

    procedure Main is
       --  Тип номера страхового свидетельства
       --  несовместим с Integer
       type Social_Security_Number is new Integer
         range 0 .. 999_99_9999;
       --      ^ В номере не более девяти
       --        цифр, и он не может быть
       --        отрицательным. Зададим
       --        это ограничение

       SSN : Social_Security_Number :=
         555_55_5555;
       --   ^ Для удобства чтения цифры
       --     можно разделять подчёркиванием

       I   : Integer;

       --  Значение -1 вызовет ошибку при
       --  выполнении. GNAT предупредит
       --  об этом при компиляции
       Invalid : Social_Security_Number := -1;
    begin
       --  Недопустимо: разные типы
       I := SSN;

       --  Тоже недопустимо
       SSN := I;

       --  Допустимо с явным преобразованием
       I := Integer (SSN);

       --  Тоже допустимо
       SSN := Social_Security_Number (I);
    end Main;

Тип :ada:`Social_Security` называется *производным типом*. Его *родительский
тип* |mdash| :ada:`Integer`.

Как показано в этом примере, при определении производного скалярного типа
(целочисленного, с плавающей запятой или перечислимого) вы можете сузить
диапазон допустимых значений.

Для перечислений тоже используется конструкция :ada:`range <range>`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Days

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);

       type Weekend_Days is new
         Days range Saturday .. Sunday;
       --  Литералы нового типа ограничены
       --  значениями Saturday и Sunday
    begin
       null;
    end Greet;

Подтипы
-------

Как мы уже видели, типы в Ada позволяют ограничить диапазон допустимых
значений. Иногда требуется ввести такое ограничение, оставаясь в пределах
одного типа. Здесь на помощь приходят подтипы. Объявление подтипа не создаёт
нового типа.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Days_Subtype

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);

       --  Объявление подтипа
       subtype Weekend_Days is
         Days range Saturday .. Sunday;
       --     ^ Ограничение подтипа

       M : Days := Sunday;

       S : Weekend_Days := M;
       --  Ошибки нет: Days и Weekend_Days
       --  относятся к одному типу
    begin
       for I in Days loop
          case I is
             --  Как и тип, подтип может служить
             --  диапазоном
             when Weekend_Days =>
                Put_Line ("Week end!");
             when others =>
                Put_Line ("Hello on "
                          & Days'Image (I));
          end case;
       end loop;
    end Greet;

Несколько подтипов предопределены в пакете :ada:`Standard` и доступны
автоматически:

.. code-block:: ada

    subtype Natural  is Integer range 0 .. Integer'Last;
    subtype Positive is Integer range 1 .. Integer'Last;

Хотя подтипы одного типа статически совместимы друг с другом, ограничения
проверяются во время выполнения. При нарушении ограничения подтипа
возбуждается исключение.

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Days_Subtype_Error
    :class: ada-run-expect-failure

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);

       subtype Weekend_Days is
         Days range Saturday .. Sunday;

       Day     : Days := Saturday;
       Weekend : Weekend_Days;
    begin
       Weekend := Day;
       --         ^ Тип совпадает, ограничение
       --           подтипа соблюдено
       Weekend := Monday;
       --         ^ Код компилируется, но
       --           возникает исключение
    end Greet;

.. _Intro_Ada_Subtype_Aliases:

Подтипы в качестве псевдонимов типов
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Ранее мы видели, как создать новый тип, объявив, например,
:ada:`type Miles is new Float`. Иногда требуется лишь ввести дополнительное имя
для существующего типа. Такое имя называют *псевдонимом* или *синонимом* типа.

В Ada для этого служат подтипы без новых ограничений. Однако в этом случае мы
лишаемся некоторых преимуществ строгой типизации. Перепишем пример, используя
псевдонимы типов:

.. code:: ada run_button project=Courses.Intro_To_Ada.Strongly_Typed_Language.Undetected_Imperial_Metric_Error

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Undetected_Imperial_Metric_Error is
       --  Объявляем два псевдонима типов
       subtype Meters is Float;
       subtype Miles is Float;

       Dist_Imperial : Miles;

       --  Объявляем константу
       Dist_Metric : constant Meters := 100.0;
    begin
       --  Преобразование в Miles не требуется
       Dist_Imperial := (Dist_Metric * 1609.0)
                          / 1000.0;

       --  Ошибка осталась незамеченной
       Dist_Imperial := Dist_Metric;

       Put_Line (Miles'Image (Dist_Imperial));
    end Undetected_Imperial_Metric_Error;

И метры (:ada:`Meters`), и мили (:ada:`Miles`) в этом примере являются
подтипами :ada:`Float`. Поэтому значения обоих подтипов можно использовать
вместе без преобразования. Так возникает именно та ошибка, которой мы хотели
избежать. Компилятор не замечает, что переменной для хранения расстояния в
милях присвоено значение в метрах. В таких случаях лучше воспользоваться
строгой типизацией и объявить тип X производным от типа Y (
:ada:`type X is new Y`).

Однако во многих ситуациях псевдонимы типов полезны. Например, если в
программе числа с плавающей запятой используются для разных целей, псевдонимы
помогут уточнить назначение переменных и сократить их имена. Вместо того чтобы
писать

.. code-block:: ada

    Paid_Amount, Due_Amount : Float;

мы можем написать

.. code-block:: ada

    subtype Amount is Float;

    Paid, Due : Amount;

.. admonition:: В других языках

    В C для создания псевдонима типа служит объявление :c:`typedef`. Например:

    .. code-block:: c

        typedef float meters;

    Это соответствует показанному выше объявлению подтипа без дополнительных
    ограничений. В других языках программирования есть аналогичные средства:

        - C++: ``using meters = float;``
        - Swift: ``typealias Meters = Double``
        - Kotlin: ``typealias Meters = Double``
        - Haskell: ``type Meters = Float``

Подтип в Ada служит псевдонимом типа только в том случае, если он не вводит
новых ограничений. Добавив к объявлению подтипа хотя бы одно новое
ограничение, мы уже не получим псевдонима. Например, следующее объявление
*нельзя* считать псевдонимом типа :ada:`Float`:

.. code-block:: ada

    subtype Meters is Float range 0.0 .. 1_000_000.0;

Рассмотрим другой пример:

.. code-block:: ada

    subtype Degree_Celsius is Float;

    subtype Liquid_Water_Temperature is
      Degree_Celsius range 0.0 .. 100.0;

    subtype Running_Water_Temperature is
      Liquid_Water_Temperature;

В этом примере :ada:`Liquid_Water_Temperature` не является псевдонимом
:ada:`Degree_Celsius`, поскольку вводит новое ограничение, которого не было в
объявлении :ada:`Degree_Celsius`. Однако здесь есть два псевдонима типов:

-  :ada:`Degree_Celsius` |mdash| псевдоним :ada:`Float`.
-  :ada:`Running_Water_Temperature` |mdash| псевдоним
   :ada:`Liquid_Water_Temperature`, хотя у самого подтипа
   :ada:`Liquid_Water_Temperature` диапазон ограничен.
