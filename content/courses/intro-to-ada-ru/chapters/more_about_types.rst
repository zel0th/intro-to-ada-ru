Подробнее о типах
=================

.. _Intro_Ada_Aggregates:

.. include:: ../../../global.txt

Агрегаты: краткая информация
----------------------------

Мы уже немало говорили об агрегатах и видели ряд примеров.
Теперь рассмотрим эту конструкцию подробнее.

Агрегат в Ada фактически является литералом составного типа.
Эта выразительная форма записи во многих случаях позволяет обойтись
без процедурного кода для инициализации структур данных.

Основное правило записи агрегатов состоит в том, что необходимо
указать *каждый компонент* массива или записи, даже если для него
задано значение по умолчанию.

Это означает, что следующий код неверен:

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Types.Incorrect_Aggregate
    :class: ada-expect-compile-error

    package Incorrect is
       type Point is record
          X, Y : Integer := 0;
       end record;

       Origin : Point := (X => 0);
    end Incorrect;

Существует несколько способов сократить запись агрегата:

-  Чтобы задать для компонента значение по умолчанию, можно
   использовать обозначение :ada:`<>`.

-  Символ :ada:`|` можно использовать для присвоения нескольким компонентам
   одинакового значения.

-  С помощью :ada:`others` можно указать все ещё не перечисленные
   компоненты, если они имеют один и тот же тип.

-  Обозначение диапазона :ada:`..` позволяет указать непрерывную
   последовательность индексов в массиве.

Однако, как только вы использовали именованное сопоставление, все
последующие компоненты также необходимо задавать с помощью
именованных сопоставлений.

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Types.Points

    package Points is
       type Point is record
          X, Y : Integer := 0;
       end record;

       type Point_Array is
         array (Positive range <>) of Point;

       --  Используем значения по умолчанию
       Origin   : Point := (X | Y => <>);

       --  Здесь тоже берём значения по умолчанию
       Origin_2 : Point := (others => <>);

       Points_1 : Point_Array := ((1, 2), (3, 4));
       Points_2 : Point_Array := (1       => (1, 2),
                                  2       => (3, 4),
                                  3 .. 20 => <>);
    end Points;

Совмещение и квалифицированные выражения
----------------------------------------

В Ada есть общее понятие совмещения имён. С ним мы уже встречались
в разделе о :ref:`перечислимых типах <Intro_Ada_Enum_Types>`.

Рассмотрим простой пример. В Ada функции с одинаковым именем
могут различаться типами параметров.

.. code:: ada no_button project=Courses.Intro_To_Ada.More_About_Types.Overloading
    :class: ada-syntax-only

    package Pkg is
       function F (A : Integer) return Integer;
       function F (A : Character) return Integer;
    end Pkg;

Этот распространённый в языках программирования приём называется
совмещением, или :wikipedia:`перегрузкой имён <Function_overloading>`.

Одна из особенностей совмещения имён в Ada заключается в том, что
неоднозначность можно разрешить по типу результата функции.

.. code:: ada no_button project=Courses.Intro_To_Ada.More_About_Types.Overloading
    :class: ada-syntax-only

    package Pkg is
       type SSID is new Integer;

       function Convert (Self : SSID)
                         return Integer;
       function Convert (Self : SSID)
                         return String;
    end Pkg;

    with Ada.Text_IO; use Ada.Text_IO;
    with Pkg;         use Pkg;

    procedure Main is
       S : String := Convert (123_145_299);
       --            ^ Верно: будет выбрана
       --              нужная функция Convert
    begin
       Put_Line (S);
    end Main;

.. attention::
    В Ada разрешение совмещения по типу допускается как для функций,
    так и для литералов перечисления. Именно поэтому у нескольких
    литералов перечисления бывает одно и то же имя. С точки зрения
    семантики литерал перечисления рассматривается как функция
    без параметров.

.. _Intro_Ada_Qualified_Expressions:

Однако иногда из-за неоднозначности невозможно определить,
к какому объявлению совмещённого имени относится конкретное
употребление этого имени. Именно здесь пригодится
квалифицированное выражение.

.. code:: ada no_button project=Courses.Intro_To_Ada.More_About_Types.Overloading_Error
    :class: ada-syntax-only, ada-expect-compile-error

    package Pkg is
       type SSID is new Integer;

       function Convert (Self : SSID)
                         return Integer;
       function Convert (Self : SSID)
                         return String;
       function Convert (Self : Integer)
                         return String;
    end Pkg;

    with Ada.Text_IO; use Ada.Text_IO;
    with Pkg;         use Pkg;

    procedure Main is
       S : String := Convert (123_145_299);
       --            ^ Ошибка: какую функцию
       --              Convert вызвать?

       S2 : String := Convert (SSID'(123_145_299));
       --                     ^ Явно указываем
       --                       тип выражения
       --                       SSID.

       --  Или объявим временную переменную

       I : SSID := 123_145_299;

       S3 : String := Convert (I);
    begin
       Put_Line (S);
    end Main;

Синтаксически квалифицированное выражение используется либо с
выражением в круглых скобках, либо с агрегатом:

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Types.Qual_Expr

    package Qual_Expr is
       type Point is record
          A, B : Integer;
       end record;

       P : Point := Point'(12, 15);

       A : Integer := Integer'(12);
    end Qual_Expr;

Как видите, квалифицированное выражение |mdash| удобный, а порой
и необходимый способ явно указать тип выражения. Это помогает
и компилятору, и другим программистам.

.. attention::
    Несмотря на внешнее сходство, преобразование типа
    и квалифицированное выражение |mdash| *не* одно и то же.

    Квалифицированное выражение указывает точный тип, в котором
    следует трактовать исходное выражение. При преобразовании типа
    предпринимается попытка преобразовать само значение. Если это
    невозможно, при выполнении программы возникает ошибка.

    Обратите внимание, что квалифицированное выражение позволяет
    перейти от одного подтипа к другому. При нарушении ограничения
    возбуждается исключение.

    .. code-block:: ada

        X : Integer := Natural'(1);

Символьные типы
---------------

Как отмечалось ранее, каждый перечислимый тип отличен от всех
остальных перечислимых типов и несовместим с ними. Однако мы ещё
не упоминали, что в качестве литералов перечисления разрешены
символьные литералы. Таким образом, помимо встроенных символьных
типов со строгой типизацией, в Ada допускаются и символьные типы,
определённые пользователем:

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Types.Character_Example
    :class: ada-expect-compile-error

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Character_Example is
       type My_Char is ('a', 'b', 'c');
       --  Наш символьный тип, перечислимый тип
       --  с тремя допустимыми значениями.

       C : Character;
       --  ^ Встроенный символьный тип
       --    (также перечислимый)

       M : My_Char;
    begin
       C := '?';
       --   ^ Символьный литерал
       --     (литерал перечисления)

       M := 'a';

       C := 65;
       --   ^ Ошибка: 65 не является
       --     значением типа Character

       C := Character'Val (65);
       --  Присваиваем символ,
       --  занимающий позицию 65
       --  в перечислении (это 'A')

       M := C;
       --   ^ Ошибка: у C тип Character,
       --     а у M тип My_Char

       M := 'd';
       --   ^ Ошибка: 'd' не входит в число
       --     литералов типа My_Char
    end Character_Example;

В этом примере мы использовали символы в определении типа :ada:`My_Char`.
