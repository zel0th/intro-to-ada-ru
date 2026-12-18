Настраиваемые модули
====================

.. include:: ../../../global.txt

Введение
--------

Настраиваемые модули в Ada используются для метапрограммирования. Если
несколько алгоритмов имеют много общего и отличаются лишь деталями, их общую
часть удобно выделить в настраиваемый модуль.

Настраиваемыми бывают подпрограммы и пакеты. Объявление настраиваемого модуля
начинается с ключевого слова :ada:`generic`. Например:

.. raph-amiard: Здесь не хватает определения метапрограммирования или ссылки на него.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Generics.Show_Simple_Generic

    generic
       type T is private;
       --  Объявление формальных типов и объектов
    --  Далее указываем одно из ключевых слов:
    --  <procedure | function | package>
    procedure Operator (Dummy : in out T);

    procedure Operator (Dummy : in out T) is
    begin
       null;
    end Operator;

Объявление формального типа
---------------------------

Формальный тип позволяет отвлечься от конкретного типа данных. Например, нам
нужен алгоритм, который работает с любым целочисленным типом или даже с любым
типом вообще, будь то числовой тип или нет. В следующем примере объявляется
формальный тип :ada:`T` для процедуры :ada:`Set`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Generics.Show_Formal_Type_Declaration

    generic
       type T is private;
       --  Формальному типу T можно сопоставить
       --  разные типы данных, например
       --  числовой тип или даже тип записи.
    procedure Set (Dummy : T);

    procedure Set (Dummy : T) is
    begin
       null;
    end Set;

Объявление :ada:`T` как :ada:`private` указывает, что ему можно сопоставить
любой определённый тип. При необходимости круг допустимых типов сужают. Вот
несколько примеров:

+-------------------------------+---------------------------------------+
| Формальный тип                | Формат                                |
+===============================+=======================================+
| Любой тип                     | :ada:`type T is private;`             |
+-------------------------------+---------------------------------------+
| Любой дискретный тип          | :ada:`type T is (<>);`                |
+-------------------------------+---------------------------------------+
| Любой тип с плавающей запятой | :ada:`type T is digits <>;`           |
+-------------------------------+---------------------------------------+

Объявление формального объекта
------------------------------

Формальные объекты аналогичны параметрам подпрограммы. Они могут ссылаться на
формальные типы, объявленные в формальной спецификации. Например:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Generics.Show_Formal_Object_Declaration

    generic
       type T is private;
       X : in out T;
       --  X доступен в процедуре Set
    procedure Set (E : T);

    procedure Set (E : T) is
       pragma Unreferenced (E, X);
    begin
       null;
    end Set;

Формальные объекты бывают входными (режим :ada:`in`) или входными и выходными
одновременно (режим :ada:`in out`).

Определение тела настраиваемого модуля
--------------------------------------

При объявлении тела настраиваемой подпрограммы или пакета ключевое слово
:ada:`generic` не повторяют. Тело записывают как обычно, используя ранее
объявленные формальные типы и объекты. Например:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Generics.Show_Generic_Body_Definition

    generic
       type T is private;
       X : in out T;
    procedure Set (E : T);

    procedure Set (E : T) is
    --  В определении тела ключевое слово
    --  generic не повторяют
    begin
       X := E;
    end Set;

Конкретизация настраиваемого модуля
-----------------------------------

Настраиваемые подпрограммы и пакеты нельзя использовать напрямую. Сначала
нужно создать экземпляр модуля, то есть конкретизировать его с помощью
ключевого слова :ada:`new`, как в следующем примере:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Generic_Instantiation

    generic
       type T is private;
       X : in out T;
       --  X доступен в процедуре Set
    procedure Set (E : T);

    procedure Set (E : T) is
    begin
       X := E;
    end Set;

    with Ada.Text_IO; use Ada.Text_IO;
    with Set;

    procedure Show_Generic_Instantiation is

       Main    : Integer := 0;
       Current : Integer;

       procedure Set_Main is new Set (T => Integer,
                                      X => Main);
       --  Формальным параметрам сопоставляем
       --  фактические типы и объекты.
       --
       --  Так же конкретизируют функции
       --  и пакеты, например:
       --
       --  function Get_Main is new ...
       --  package Integer_Queue is new ...

    begin
       Current := 10;

       Set_Main (Current);
       Put_Line ("Value of Main is "
                 & Integer'Image (Main));
    end Show_Generic_Instantiation;

В приведённом выше примере мы создаём экземпляр настраиваемой процедуры
:ada:`Set`. Формальным параметрам :ada:`T` и :ada:`X` мы сопоставляем
фактические параметры, в данном случае тип :ada:`Integer` и переменную
:ada:`Main`.

Настраиваемые пакеты
--------------------

В предыдущих примерах мы рассматривали настраиваемые подпрограммы. Перейдём к
настраиваемым пакетам. Синтаксис аналогичен. За ключевым словом
:ada:`generic` следуют формальные объявления. Единственное отличие состоит в
том, что вместо ключевого слова :ada:`procedure` или :ada:`function`
указывается :ada:`package`.

Вот пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Generic_Package

    generic
       type T is private;
    package Element is

       procedure Set (E : T);
       procedure Reset;
       function Get return T;
       function Is_Valid return Boolean;

       Invalid_Element : exception;

    private
       Value : T;
       Valid : Boolean := False;
    end Element;

    package body Element is

       procedure Set (E : T) is
       begin
          Value := E;
          Valid := True;
       end Set;

       procedure Reset is
       begin
          Valid := False;
       end Reset;

       function Get return T is
       begin
          if not Valid then
             raise Invalid_Element;
          end if;
          return Value;
       end Get;

       function Is_Valid return Boolean is (Valid);
    end Element;

    with Ada.Text_IO; use Ada.Text_IO;
    with Element;

    procedure Show_Generic_Package is

       package I is new Element (T => Integer);

       procedure Display_Initialized is
       begin
          if I.Is_Valid then
             Put_Line ("Value is initialized");
          else
             Put_Line ("Value is not initialized");
          end if;
       end Display_Initialized;

    begin
       Display_Initialized;

       Put_Line ("Initializing...");
       I.Set (5);
       Display_Initialized;
       Put_Line ("Value is now set to "
                 & Integer'Image (I.Get));

       Put_Line ("Resetting...");
       I.Reset;
       Display_Initialized;

    end Show_Generic_Package;

В приведённом выше примере мы создали простой контейнер с именем
:ada:`Element`, содержащий всего один элемент. Контейнер отслеживает, был ли
элемент инициализирован.

Определив пакет :ada:`Element`, мы создаём его экземпляр :ada:`I`. С этим
экземпляром мы работаем, вызывая подпрограммы пакета (:ada:`Set`,
:ada:`Reset` и :ada:`Get`).

.. _Intro_Ada_Formal_Subprograms:

Формальные подпрограммы
-----------------------

Помимо формальных типов и объектов, мы можем объявлять формальные
подпрограммы и пакеты. В этом курсе мы рассмотрим только формальные
подпрограммы. Формальные пакеты обсуждаются в углублённом курсе.

Для объявления формальной подпрограммы мы используем ключевое слово
:ada:`with`. В приведённом ниже примере мы объявляем формальную функцию
:ada:`Comparison`, которую будет вызывать настраиваемая процедура
:ada:`Check`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Formal_Subprogram

    generic
       Description : String;
       type T is private;
       with function Comparison (X, Y : T)
                                 return Boolean;
    procedure Check (X, Y : T);

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Check (X, Y : T) is
       Result : Boolean;
    begin
       Result := Comparison (X, Y);
       if Result then
          Put_Line
            ("Comparison ("
             & Description
             & ") between arguments is OK!");
       else
          Put_Line
            ("Comparison ("
             & Description
             & ") between arguments is not OK!");
       end if;
    end Check;

    with Check;

    procedure Show_Formal_Subprogram is

       A, B : Integer;

       procedure Check_Is_Equal is new
         Check (Description => "equality",
                T           => Integer,
                Comparison  => Standard."=");
       --  Формальной функции Comparison
       --  сопоставляем стандартную операцию
       --  проверки на равенство для Integer
    begin
       A := 0;
       B := 1;
       Check_Is_Equal (A, B);
    end Show_Formal_Subprogram;

Пример конкретизации пакетов ввода-вывода
-----------------------------------------

В Ada есть настраиваемые пакеты ввода-вывода, которые можно конкретизировать
для стандартных и производных типов. Так, настраиваемый пакет :ada:`Float_IO`
предоставляет процедуры :ada:`Put` и :ada:`Get`. В стандартной библиотеке
есть экземпляр этого пакета, :ada:`Float_Text_IO`. Вот его определение:

.. code-block:: ada

    with Ada.Text_IO;

    package Ada.Float_Text_IO is new Ada.Text_IO.Float_IO (Float);

Его можно использовать непосредственно с любым объектом типа :ada:`Float`.
Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Float_Text_IO

    with Ada.Float_Text_IO;

    procedure Show_Float_Text_IO is
       X : constant Float := 2.5;

       use Ada.Float_Text_IO;
    begin
       Put (X);
    end Show_Float_Text_IO;

Создание экземпляров настраиваемых пакетов ввода-вывода полезно и для
производных типов. Например, создадим новый тип :ada:`Price`. Его значения
нужно выводить с двумя цифрами после десятичной точки, без показателя
степени.

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Float_IO_Inst

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Float_IO_Inst is

       type Price is digits 3;

       package Price_IO is new
         Ada.Text_IO.Float_IO (Price);

       P : Price;
    begin
       --  Ноль отключает вывод показателя степени
       Price_IO.Default_Exp  := 0;

       P := 2.5;
       Price_IO.Put (P);
       New_Line;

       P := 5.75;
       Price_IO.Put (P);
       New_Line;
    end Show_Float_IO_Inst;

Задавая значение :ada:`Default_Exp` в экземпляре :ada:`Price_IO`, мы
управляем форматом вывода переменных типа :ada:`Price`. Нулевое значение
*отключает* вывод показателя степени. Пример можно записать и так:

.. code-block:: ada

    -- [...]

       type Price is new Float;

       package Price_IO is new
         Ada.Text_IO.Float_IO (Price);

    begin
       Price_IO.Default_Aft  := 2;
       Price_IO.Default_Exp  := 0;

В этом случае мы также изменяем :ada:`Default_Aft`, чтобы при вызове
:ada:`Put` получить две цифры после десятичной точки.

В дополнение к настраиваемому пакету :ada:`Float_IO` в :ada:`Ada.Text_IO`
доступны следующие настраиваемые пакеты:

-  :ada:`Enumeration_IO` для перечислимых типов
-  :ada:`Integer_IO` для целочисленных типов
-  :ada:`Modular_IO` для модульных типов
-  :ada:`Fixed_IO` для типов с фиксированной запятой
-  :ada:`Decimal_IO` для десятичных типов

Перепишем предыдущий пример с использованием десятичного типа:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Decimal_IO_Inst

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Decimal_IO_Inst is

       type Price is delta 10.0 ** (-2) digits 12;

       package Price_IO is new
         Ada.Text_IO.Decimal_IO (Price);

       P : Price;
    begin
       Price_IO.Default_Exp  := 0;

       P := 2.5;
       Price_IO.Put (P);
       New_Line;

       P := 5.75;
       Price_IO.Put (P);
       New_Line;
    end Show_Decimal_IO_Inst;

Пример абстрактного типа данных
-------------------------------

Важное применение настраиваемых модулей состоит в моделировании абстрактных
типов данных (АТД). В Ada есть целая библиотека таких АТД, реализованных с
помощью настраиваемых модулей, :ada:`Ada.Containers`. Она описана в
:ref:`разделе о контейнерах <Intro_Ada_Containers>`.

Типичным примером АТД является стек:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Show_Stack

    generic
       Max : Positive;
       type T is private;
    package Stacks is

       type Stack is limited private;

       Stack_Underflow, Stack_Overflow : exception;

       function Is_Empty (S : Stack) return Boolean;

       function Pop (S : in out Stack) return T;

       procedure Push (S : in out Stack;
                       V :        T);

    private

       type Stack_Array is
         array (Natural range <>) of T;

       Min : constant := 1;

       type Stack is record
          Container : Stack_Array (Min .. Max);
          Top       : Natural := Min - 1;
       end record;

    end Stacks;

    package body Stacks is

       function Is_Empty (S : Stack) return Boolean is
         (S.Top < S.Container'First);

       function Is_Full (S : Stack) return Boolean is
         (S.Top >= S.Container'Last);

       function Pop (S : in out Stack) return T is
       begin
          if Is_Empty (S) then
             raise Stack_Underflow;
          else
             return X : T do
                X     := S.Container (S.Top);
                S.Top := S.Top - 1;
             end return;
          end if;
       end Pop;

       procedure Push (S : in out Stack;
                       V :        T) is
       begin
          if Is_Full (S) then
             raise Stack_Overflow;
          else
             S.Top               := S.Top + 1;
             S.Container (S.Top) := V;
          end if;
       end Push;

    end Stacks;

    with Ada.Text_IO; use Ada.Text_IO;
    with Stacks;

    procedure Show_Stack is

       package Integer_Stacks is new
         Stacks (Max => 10,
                 T   => Integer);
       use Integer_Stacks;

       Values : Integer_Stacks.Stack;

    begin
       Push (Values, 10);
       Push (Values, 20);

       Put_Line ("Last value was "
                 & Integer'Image (Pop (Values)));
    end Show_Stack;

В этом примере мы сначала создаём настраиваемый пакет :ada:`Stacks`, а затем
конкретизируем его, чтобы получить стек вместимостью до десяти целых чисел.

Обмен значениями
----------------

Рассмотрим простую процедуру, которая меняет местами значения двух переменных
типа :ada:`Color`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Test_Non_Generic_Swap_Colors

    package Colors is
       type Color is (Black, Red, Green,
                      Blue, White);

       procedure Swap_Colors (X, Y : in out Color);
    end Colors;

    package body Colors is

       procedure Swap_Colors (X, Y : in out Color) is
          Tmp : constant Color := X;
       begin
          X := Y;
          Y := Tmp;
       end Swap_Colors;

    end Colors;

    with Ada.Text_IO; use Ada.Text_IO;
    with Colors;      use Colors;

    procedure Test_Non_Generic_Swap_Colors is
       A, B, C : Color;
    begin
       A := Blue;
       B := White;
       C := Red;

       Put_Line ("Value of A is "
                 & Color'Image (A));
       Put_Line ("Value of B is "
                 & Color'Image (B));
       Put_Line ("Value of C is "
                 & Color'Image (C));

       New_Line;
       Put_Line ("Swapping A and C...");
       New_Line;
       Swap_Colors (A, C);

       Put_Line ("Value of A is "
                 & Color'Image (A));
       Put_Line ("Value of B is "
                 & Color'Image (B));
       Put_Line ("Value of C is "
                 & Color'Image (C));
    end Test_Non_Generic_Swap_Colors;

В этом примере :ada:`Swap_Colors` работает только с типом :ada:`Color`.
Однако сам алгоритм годится для самых разных типов, от перечисления до
сложной записи с множеством полей. Меняется лишь тип данных. Если мы захотим
поменять местами значения переменных типа :ada:`Integer`, писать ту же
процедуру ещё раз ни к чему. Такой алгоритм удобно оформить в виде
настраиваемого модуля.

В приведённом ниже примере мы создадим настраиваемую версию
:ada:`Swap_Colors` и назовём её :ada:`Generic_Swap`. Объявление формального
типа :ada:`T` позволяет применять эту версию к разным типам данных.

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Test_Swap_Colors

    generic
       type T is private;
    procedure Generic_Swap (X, Y : in out T);

    procedure Generic_Swap (X, Y : in out T) is
       Tmp : constant T := X;
    begin
       X := Y;
       Y := Tmp;
    end Generic_Swap;

    with Generic_Swap;

    package Colors is

       type Color is (Black, Red, Green,
                      Blue, White);

       procedure Swap_Colors is new
         Generic_Swap (T => Color);

    end Colors;

    with Ada.Text_IO;  use Ada.Text_IO;
    with Colors;       use Colors;

    procedure Test_Swap_Colors is
       A, B, C : Color;
    begin
       A := Blue;
       B := White;
       C := Red;

       Put_Line ("Value of A is "
                 & Color'Image (A));
       Put_Line ("Value of B is "
                 & Color'Image (B));
       Put_Line ("Value of C is "
                 & Color'Image (C));

       New_Line;
       Put_Line ("Swapping A and C...");
       New_Line;
       Swap_Colors (A, C);

       Put_Line ("Value of A is "
                 & Color'Image (A));
       Put_Line ("Value of B is "
                 & Color'Image (B));
       Put_Line ("Value of C is "
                 & Color'Image (C));
    end Test_Swap_Colors;

Мы получили ту же процедуру :ada:`Swap_Colors`, что и в первой версии
алгоритма, объявив её как экземпляр настраиваемой процедуры
:ada:`Generic_Swap`. Чтобы сопоставить формальному типу :ada:`T` тип
:ada:`Color`, мы передаём последний в качестве аргумента при конкретизации
:ada:`Generic_Swap`.

Обратный порядок элементов массива
----------------------------------

Обмен двумя значениями служит одним из простейших примеров использования
настраиваемых модулей. Теперь рассмотрим алгоритм, который переставляет
элементы массива в обратном порядке. Начнём с обычной процедуры, рассчитанной
только на тип :ada:`Color`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Test_Non_Generic_Reverse_Colors

    package Colors is

       type Color is (Black, Red, Green,
                      Blue, White);

       type Color_Array is
         array (Integer range <>) of Color;

       procedure Reverse_It (X : in out Color_Array);

    end Colors;

    package body Colors is

       procedure Reverse_It (X : in out Color_Array)
       is
       begin
          for I in X'First ..
                   (X'Last + X'First) / 2 loop
             declare
                Tmp     : Color;
                X_Left  : Color
                  renames X (I);
                X_Right : Color
                  renames X (X'Last + X'First - I);
             begin
                Tmp     := X_Left;
                X_Left  := X_Right;
                X_Right := Tmp;
             end;
          end loop;
       end Reverse_It;

    end Colors;

    with Ada.Text_IO; use Ada.Text_IO;
    with Colors;      use Colors;

    procedure Test_Non_Generic_Reverse_Colors is

       My_Colors : Color_Array (1 .. 5) :=
         (Black, Red, Green, Blue, White);

    begin
       for C of My_Colors loop
          Put_Line ("My_Color: " & Color'Image (C));
       end loop;

       New_Line;
       Put_Line ("Reversing My_Color...");
       New_Line;
       Reverse_It (My_Colors);

       for C of My_Colors loop
          Put_Line ("My_Color: " & Color'Image (C));
       end loop;

    end Test_Non_Generic_Reverse_Colors;

Процедура :ada:`Reverse_It` принимает массив цветов. Сначала она меняет
местами первый и последний элементы, затем второй и предпоследний и так далее
до середины массива. В результате элементы располагаются в обратном порядке,
как видно из вывода тестовой программы.

Чтобы обобщить эту процедуру, объявим три формальных типа:

    - тип элемента массива (в примере :ada:`Color`)

    - тип индекса массива (в примере :ada:`Integer`)

    - тип самого массива (в примере :ada:`Color_Array`)

.. _Intro_Ada_Generic_Reverse_Colors_Example:

Вот настраиваемая версия алгоритма:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Test_Reverse_Colors

    generic
       type T is private;
       type Index is range <>;
       type Array_T is
         array (Index range <>) of T;
    procedure Generic_Reverse (X : in out Array_T);

    procedure Generic_Reverse (X : in out Array_T) is
    begin
       for I in X'First ..
                (X'Last + X'First) / 2 loop
          declare
             Tmp     : T;
             X_Left  : T
               renames X (I);
             X_Right : T
               renames X (X'Last + X'First - I);
          begin
             Tmp     := X_Left;
             X_Left  := X_Right;
             X_Right := Tmp;
          end;
       end loop;
    end Generic_Reverse;

    with Generic_Reverse;

    package Colors is

       type Color is (Black, Red, Green,
                      Blue, White);

       type Color_Array is
         array (Integer range <>) of Color;

       procedure Reverse_It is new
         Generic_Reverse (T       => Color,
                          Index   => Integer,
                          Array_T => Color_Array);

    end Colors;

    with Ada.Text_IO; use Ada.Text_IO;
    with Colors;      use Colors;

    procedure Test_Reverse_Colors is

       My_Colors : Color_Array (1 .. 5) :=
         (Black, Red, Green, Blue, White);

    begin
       for C of My_Colors loop
          Put_Line ("My_Color: "
                    & Color'Image (C));
       end loop;

       New_Line;
       Put_Line ("Reversing My_Color...");
       New_Line;
       Reverse_It (My_Colors);

       for C of My_Colors loop
          Put_Line ("My_Color: "
                    & Color'Image (C));
       end loop;

    end Test_Reverse_Colors;

Итак, мы выделили три параметра алгоритма:

    - :ada:`T` задаёт тип элементов массива

    - :ada:`Index` задаёт тип индекса массива

    - :ada:`Array_T` задаёт тип массива и использует формальные объявления
      типов :ada:`T` и :ada:`Index`.

Тестовое приложение
-------------------

В предыдущем примере мы обобщили только сам алгоритм перестановки элементов
массива. Аналогичным образом можно обобщить и наше небольшое тестовое
приложение. Это пригодится, если мы решим протестировать другие процедуры,
меняющие элементы массива.

Для этого снова выберем, какие части программы сделаем настраиваемыми.
Объявим следующие формальные параметры:

    - строку :ada:`S`, содержащую имя массива

    - функцию :ada:`Image`, преобразующую элемент типа :ada:`T` в строку

    - процедуру :ada:`Test`, которая выполняет некоторую операцию с массивом.

Обратите внимание, что :ada:`Image` и :ada:`Test` являются примерами
формальных подпрограмм, а :ada:`S` - примером формального объекта.

Вот версия тестового приложения, в которой используется настраиваемая
процедура :ada:`Perform_Test`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Generics.Test_Reverse_Colors_2

    generic
       type T is private;
       type Index is range <>;
       type Array_T is
         array (Index range <>) of T;
    procedure Generic_Reverse (X : in out Array_T);

    procedure Generic_Reverse (X : in out Array_T) is
    begin
       for I in X'First ..
                (X'Last + X'First) / 2 loop
          declare
             Tmp     : T;
             X_Left  : T
               renames X (I);
             X_Right : T
               renames X (X'Last + X'First - I);
          begin
             Tmp     := X_Left;
             X_Left  := X_Right;
             X_Right := Tmp;
          end;
       end loop;
    end Generic_Reverse;

    generic
       type T is private;
       type Index is range <>;
       type Array_T is
         array (Index range <>) of T;
       S : String;
       with function Image (E : T)
                            return String is <>;
       with procedure Test (X : in out Array_T);
    procedure Perform_Test (X : in out Array_T);

    with Ada.Text_IO;  use Ada.Text_IO;

    procedure Perform_Test (X : in out Array_T) is
    begin
       for C of X loop
          Put_Line (S & ": " & Image (C));
       end loop;

       New_Line;
       Put_Line ("Testing " & S & "...");
       New_Line;
       Test (X);

       for C of X loop
          Put_Line (S & ": " & Image (C));
       end loop;
    end Perform_Test;

    with Generic_Reverse;

    package Colors is

       type Color is (Black, Red, Green,
                      Blue, White);

       type Color_Array is
         array (Integer range <>) of Color;

       procedure Reverse_It is new
         Generic_Reverse (T       => Color,
                          Index   => Integer,
                          Array_T => Color_Array);

    end Colors;

    with Colors;       use Colors;
    with Perform_Test;

    procedure Test_Reverse_Colors is

       procedure Perform_Test_Reverse_It is new
         Perform_Test (T       => Color,
                       Index   => Integer,
                       Array_T => Color_Array,
                       S       => "My_Color",
                       Image   => Color'Image,
                       Test    => Reverse_It);

       My_Colors : Color_Array (1 .. 5) :=
         (Black, Red, Green, Blue, White);

    begin
       Perform_Test_Reverse_It (My_Colors);
    end Test_Reverse_Colors;

В этом примере мы создаём процедуру :ada:`Perform_Test_Reverse_It` как
экземпляр настраиваемой процедуры :ada:`Perform_Test`. Обратите внимание на
два аргумента:

    - формальной функции :ada:`Image` соответствует атрибут :ada:`'Image`
      типа :ada:`Color`

    - формальной процедуре :ada:`Test` соответствует процедура
      :ada:`Reverse_It` из пакета :ada:`Colors`.
