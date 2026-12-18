Массивы
========

.. include:: ../../../global.txt

Массивы |mdash| ещё одно основное семейство составных типов в Ada.

.. _Intro_Ada_Array_Type_Declaration:

Объявление типа массива
-----------------------

Массивы в Ada задают непрерывные последовательности элементов, к которым
обращаются по индексу.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Greet

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       type My_Int is range 0 .. 1000;
       type Index is range 1 .. 5;

       type My_Int_Array is
         array (Index) of My_Int;
       --                 ^ Тип элементов
       --       ^ Границы массива
       Arr : My_Int_Array := (2, 3, 5, 7, 11);
       --                    ^ Литерал массива
       --                      (агрегат)

       V : My_Int;
    begin
       for I in Index loop
          V := Arr (I);
          --        ^ Берём элемент с индексом I
          Put (My_Int'Image (V));
       end loop;
       New_Line;
    end Greet;

Прежде всего обратите внимание, что мы указали тип индекса массива. От этого
типа зависит размер массива. Здесь мы объявили целочисленный тип :ada:`Index`
с диапазоном от :ada:`1` до :ada:`5`. Поэтому в каждом экземпляре массива
будет пять элементов с индексами от 1 до 5.

Хотя в этом примере в качестве индекса использован целочисленный тип, в Ada
для индексации массива подходит любой дискретный тип, включая
:ref:`перечислимые типы <Intro_Ada_Enum_Types>`. Скоро мы увидим, что это
даёт.

Обратите внимание и на синтаксис обращения к элементу массива по индексу. Он
такой же, как при вызове функции. За именем массива следует индекс в скобках.

Таким образом, от того, что обозначает :ada:`A`, зависит, как следует понимать
выражение :ada:`A (B)` |mdash| как вызов функции или как обращение к элементу
массива.

Наконец, обратите внимание, как мы инициализируем массив выражением
:ada:`(2, 3, 5, 7, 11)`. Это ещё один вид агрегата в Ada. В некотором смысле он служит
литералом массива, подобно тому как :ada:`3` служит литералом целого числа. У
этой записи есть ряд полезных свойств, с которыми мы познакомимся позднее.
Подробно они рассмотрены в разделе об :ref:`агрегатах <Intro_Ada_Aggregates>`.

В примере встречаются и две процедуры из :ada:`Ada.Text_IO`, не связанные с
массивами:

*  :ada:`Put` выводит строку без перехода на следующую.

*  :ada:`New_Line` переводит вывод на следующую строку.

Теперь рассмотрим подробнее, как использовать произвольный дискретный тип для
индексации массива.

.. admonition:: В других языках

    С точки зрения семантики массив в Ada |mdash| это цельная структура
    данных. В отличие от C и C++, здесь массив не преобразуется неявно в
    указатель на свой первый элемент.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Array_Bounds_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Array_Bounds_Example is
       type My_Int is range 0 .. 1000;

       type Index is range 11 .. 15;
       --                  ^ Нижняя граница
       --                    произвольна

       type My_Int_Array is
         array (Index) of My_Int;

       Tab : constant My_Int_Array :=
               (2, 3, 5, 7, 11);
    begin
       for I in Index loop
          Put (My_Int'Image (Tab (I)));
       end loop;
       New_Line;
    end Array_Bounds_Example;

В частности, границы массива могут быть произвольными. В первом примере индекс
первого элемента массива был равен :ada:`1`, а в примере выше он равен
:ada:`11`.

В Ada это вполне допустимо. Более того, поскольку диапазон в цикле задан типом
индекса, код обхода массива менять не пришлось.

Отсюда следует важный принцип работы с массивами. Поскольку границы могут
меняться, лучше избегать явного указания их значений в коде, который
обрабатывает массив. В предыдущем примере мы правильно поступили, использовав
тип индекса. А вот так писать цикл :ada:`for` не рекомендуется, хотя он и
работает правильно:

.. code-block:: ada

    for I in 11 .. 15 loop
       Tab (I) := Tab (I) * 2;
    end loop;

Поскольку для индексации массива подходит любой дискретный тип, возьмём
перечислимый тип.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Month_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Month_Example is
       type Month_Duration is range 1 .. 31;
       type Month is (Jan, Feb, Mar, Apr,
                      May, Jun, Jul, Aug,
                      Sep, Oct, Nov, Dec);

       type My_Int_Array is
         array (Month) of Month_Duration;
       --       ^ Индексом служит значение
       --         перечислимого типа

       Tab : constant My_Int_Array :=
       --    ^ В отличие от переменной, константу
       --      изменить нельзя
         (31, 28, 31, 30, 31, 30,
          31, 31, 30, 31, 30, 31);
       --  Число дней в каждом месяце
       --  (без учёта високосных лет)

       Feb_Days : Month_Duration := Tab (Feb);
       --  Число дней в феврале
    begin
       for M in Month loop
          Put_Line
            (Month'Image (M) & " has "
             & Month_Duration'Image (Tab (M))
             & " days.");
       --    ^ Операция конкатенации
       end loop;
    end Month_Example;

В этом примере мы выполнили три действия:

-  Объявили тип массива, который каждому месяцу ставит в соответствие число
   дней в нём.

-  Создали массив и инициализировали его агрегатом, указав фактическое число
   дней в каждом месяце.

-  Обошли массив, печатая названия месяцев и число дней в каждом из них.

Значения перечислимых типов особенно удобны в качестве индексов при создании
таких соответствий. В Ada этот приём применяется часто.

Доступ по индексу
-----------------

Мы уже видели синтаксис обращения к элементам массива. Однако следует
отметить еще несколько моментов.

Во-первых, на индексы массивов тоже распространяется строгая типизация Ada.
Если в качестве индекса использовать значение неподходящего типа, компилятор
сообщит об ошибке.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Greet_2
    :class: ada-expect-compile-error

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       type My_Int is range 0 .. 1000;

       type My_Index   is range 1 .. 5;
       type Your_Index is range 1 .. 5;

       type My_Int_Array is
         array (My_Index) of My_Int;

       Tab : My_Int_Array := (2, 3, 5, 7, 11);
    begin
       for I in Your_Index loop
          Put (My_Int'Image (Tab (I)));
       --                         ^ Ошибка компиляции
       end loop;
       New_Line;
    end Greet;

Во-вторых, в Ada проверяется выход за границы массива. При попытке обратиться
к элементу за пределами массива возникнет ошибка времени выполнения. В языках
без такой проверки программа могла бы обратиться к произвольной области
памяти.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Greet_3
    :class: ada-run-expect-failure

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       type My_Int is range 0 .. 1000;
       type Index  is range 1 .. 5;

       type My_Int_Array is
         array (Index) of My_Int;

       Tab : My_Int_Array := (2, 3, 5, 7, 11);
    begin
       for I in Index range 2 .. 6 loop
          Put (My_Int'Image (Tab (I)));
          --                      ^ Возникнет
          --                        исключение при
          --                        I = 6
       end loop;
       New_Line;
    end Greet;

Более простые объявления массива
--------------------------------

В предыдущих примерах мы всегда явно объявляли тип индекса массива. Это
полезно для контроля типов и удобства чтения, но иногда достаточно указать
диапазон значений. Ada допускает и такую запись.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Simple_Array_Bounds

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Simple_Array_Bounds is
       type My_Int is range 0 .. 1000;

       type My_Int_Array is
         array (1 .. 5) of My_Int;
       --       ^ Подтип Integer

       Tab : constant My_Int_Array :=
               (2, 3, 5, 7, 11);
    begin
       for I in 1 .. 5 loop
       --       ^ Подтип Integer
          Put (My_Int'Image (Tab (I)));
       end loop;
       New_Line;
    end Simple_Array_Bounds;

В этом примере диапазон индексов массива задаёт анонимный подтип
:ada:`Integer`, который и используется для индексации массива.

Таким образом, индекс имеет тип :ada:`Integer`. Когда в цикле :ada:`for`
используется анонимный диапазон, как в примере выше, параметр цикла тоже имеет
тип :ada:`Integer`. Поэтому :ada:`I` подходит для индексации :ada:`Tab`.

Для задания границ массива подходит и именованный подтип.

.. _Intro_Ada_Range_Attribute:

Атрибут Range
-------------

Ранее мы отметили, что при обходе массива лучше не указывать его границы явно,
и показали, как использовать тип или подтип индекса в цикле :ada:`for`. Но как
обойти массив, если диапазон индексов анонимный и у него нет имени, на которое
можно сослаться? В этом случае поможет атрибут :ada:`'Range`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Range_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Range_Example is
       type My_Int is range 0 .. 1000;

       type My_Int_Array is
         array (1 .. 5) of My_Int;

       Tab : constant My_Int_Array :=
               (2, 3, 5, 7, 11);
    begin
       for I in Tab'Range loop
       --          ^ Диапазон индексов Tab
          Put (My_Int'Image (Tab (I)));
       end loop;
       New_Line;
    end Range_Example;

Если нужно управлять границами по отдельности, воспользуемся атрибутами
:ada:`'First` и :ada:`'Last`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Array_Attributes_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Array_Attributes_Example is
       type My_Int is range 0 .. 1000;

       type My_Int_Array is
         array (1 .. 5) of My_Int;

       Tab : My_Int_Array :=
               (2, 3, 5, 7, 11);
    begin
       for I in Tab'First .. Tab'Last - 1 loop
       --          ^ Все индексы,
       --            кроме последнего
          Put (My_Int'Image (Tab (I)));
       end loop;
       New_Line;
    end Array_Attributes_Example;

В этих примерах атрибуты :ada:`'Range`, :ada:`'First` и :ada:`'Last` применимы
как к экземплярам массива, так и к имени его типа.

У массива :ada:`A` есть ещё один полезный атрибут, не показанный в примерах
выше. Атрибут :ada:`A'Length` возвращает число элементов массива :ada:`A`.

Допустимы и иногда полезны «пустые массивы», в которых нет ни одного элемента.
Чтобы получить такой массив, задайте диапазон индексов, у которого верхняя
граница меньше нижней.

.. _Intro_Ada_Unconstrained_Array_Types:

Неограниченные массивы
----------------------

.. raw:: latex

    \setlength{\parskip}{4.3pt plus 1pt minus .5pt}

Теперь рассмотрим одну из самых полезных возможностей, которые Ada
предоставляет для работы с массивами.

У всех объявленных до сих пор типов массивов размер фиксирован. У всех
экземпляров одного типа одинаковы границы, а значит, и число элементов, и
размер.

В Ada допускаются также типы массивов без фиксированных границ. Тогда границы
задают при создании экземпляра типа.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Unconstrained_Array_Example

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Unconstrained_Array_Example is
       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);

       type Workload_Type is
         array (Days range <>) of Natural;
       --  Неопределённый тип массива
       --       ^ Границы имеют тип Days,
       --         но пока неизвестны

       Workload : constant
         Workload_Type (Monday .. Friday) :=
       --               ^ Границы задаются
       --                 при объявлении
          (Friday => 7, others => 8);
       --               ^ Значение по умолчанию
       --  ^ Задаём элемент по имени индекса
    begin
       for I in Workload'Range loop
          Put_Line (Integer'Image (Workload (I)));
       end loop;
    end Unconstrained_Array_Example;

Запись :ada:`Days range <>` указывает, что границы массива пока неизвестны.
Сравним два способа задания индекса с помощью произвольного дискретного типа
:ada:`Discrete_Type`. Если в объявлении типа массива написать просто
:ada:`Discrete_Type`, этот тип задаст и тип индекса, и диапазон его значений
для каждого экземпляра массива.

Если же написать :ada:`Discrete_Type range <>`, типом индекса по-прежнему
будет :ada:`Discrete_Type`, но у разных экземпляров массива границы в пределах
этого типа могут различаться.

Тип массива, в котором индекс задан в виде :ada:`Discrete_Type range <>`,
называется *неограниченным типом массива*. Как мы видели выше, границы такого
массива нужно задать при создании экземпляра.

Пример иллюстрирует и другие формы записи агрегата. Элементы задают по имени,
указывая значение индекса слева от стрелки. Так, :ada:`1 => 2` означает
«присвоить значение 2 элементу массива с индексом 1», а :ada:`others => 8`
|mdash| «присвоить значение 8 всем остальным элементам, для которых в этом
агрегате ещё не задано значение».

.. attention::
    Знак :ada:`<>` (по-английски *box*) в Ada часто служит подстановочным
    знаком или заполнителем. Обычно он означает, что на этом месте допустимо
    любое подходящее значение.

.. admonition:: В других языках

    На первый взгляд неограниченные массивы в Ada похожи на массивы переменной
    длины в C. Но в Ada это полноценные значения. Их можно передавать
    подпрограммам в качестве параметров и возвращать из функций. Границы
    массива входят в его значение, поэтому отдельно передавать их или длину
    массива не требуется. Все эти сведения доступны через уже знакомые нам
    атрибуты :ada:`'First`, :ada:`'Last`, :ada:`'Range` и :ada:`'Length`.

.. _Intro_Ada_Unconstrained_Array_Type_Instance_Bound:

Хотя у разных экземпляров одного и того же неограниченного типа массива
границы могут различаться, у каждого экземпляра они неизменны в течение всего
срока его существования. Это позволяет эффективно реализовать неограниченные
массивы в Ada. Их можно размещать в стеке, тогда как в таких языках, как Java,
для массивов приходится выделять память в куче.

Предопределённый тип String
---------------------------

Мы уже не раз отмечали, что такие важные встроенные типы, как :ada:`Boolean` и
:ada:`Integer`, определяются теми же средствами, которые доступны
программисту. Это справедливо и для строк. Тип :ada:`String` в Ada |mdash|
обычный массив.

Вот как определяется тип строки в Ada:

.. code-block:: ada

    type String is
      array (Positive range <>) of Character;

Для удобства работы со строками в Ada предусмотрена всего одна дополнительная
возможность |mdash| особая форма записи литералов. Она показана в следующем
примере.

.. hint::
    Строковые литералы |mdash| это сокращённая форма записи агрегатов. Поэтому
    в следующем примере :ada:`A` и :ada:`B` имеют одинаковое значение.

    .. code:: ada no_button project=Courses.Intro_To_Ada.Arrays.String_Literals

        package String_Literals is
            --  Эти два объявления равнозначны
            A : String (1 .. 11) := "Hello World";
            B : String (1 .. 11) :=
                ('H', 'e', 'l', 'l', 'o', ' ',
                 'W', 'o', 'r', 'l', 'd');
        end String_Literals;

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Greet_4

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       Message : String (1 .. 11) := "dlroW olleH";
       --        ^ Предопределённый тип массива
       --          Тип элементов: Character
    begin
       for I in reverse Message'Range loop
          --    ^ Обход в обратном порядке
          Put (Message (I));
       end loop;
       New_Line;
    end Greet;

Явно указывать границы объекта неудобно, ведь для этого приходится вручную
подсчитывать символы в литерале. К счастью, в Ada есть и более простой способ.

Если при создании экземпляра неограниченного типа массива задано начальное
значение, границы можно опустить. Они вычисляются по выражению инициализации.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Greet_5

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
       Message : constant String := "dlroW olleH";
       --                 ^ Границы определяются
       --                   автоматически по
       --                   начальному значению
    begin
       for I in reverse Message'Range loop
          Put (Message (I));
       end loop;
       New_Line;
    end Greet;

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Constant_Integer_Array

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
       type Integer_Array is
         array (Natural range <>) of Integer;

       My_Array : constant Integer_Array :=
                    (1, 2, 3, 4);
       --         ^^^^^^^^^^^^^^^^^^^^^
       --          Границы определяются
       --          автоматически по
       --          начальному значению
    begin
        null;
    end Main;

.. attention::
    Как видите, стандартный тип :ada:`String` в Ada |mdash| массив со всеми
    преимуществами и недостатками массивов. Строка размещается в стеке, доступ
    к её элементам эффективен, а границы неизменны.

    Если вам нужен аналог :cpp:`std::string` из C++, воспользуйтесь
    :ref:`неограниченными строками <Intro_Ada_Unbounded_Strings>` из
    стандартной библиотеки Ada. Такой тип ведёт себя как автоматически
    управляемый изменяемый буфер, в конец которого можно дописывать данные.

Ограничения
-----------

Важно помнить, что границы массива *должны* быть известны при создании
экземпляра. Например, следующее объявление недопустимо:

.. code-block:: ada

    declare
       A : String;
    begin
       A := "World";
    end;

После инициализации массива значения его элементов можно изменять, а вот
границы массива и, следовательно, его размер остаются неизменными. Поэтому
второе присваивание в следующем примере ошибочно:

.. code-block:: ada

    declare
       A : String := "Hello";
    begin
       A := "World";       --  Длина совпадает
       A := "Hello World"; --  Ошибка: другая длина
    end;

В столь простом случае компилятор, скорее всего, выдаст предупреждение. Однако
в общем случае он не в состоянии заранее определить, подходит ли присваиваемое
значение по длине. Поэтому обычно такая ошибка обнаруживается во время
выполнения.

.. _Intro_Ada_Indefinite_Subtype:

.. admonition:: Обратите внимание

    Размер объекта во время компиляции может быть неизвестен и для других
    типов. Подробнее мы обсудим это позже.

    Говорят, что такие объекты относятся к *неопределённому подтипу*. Размер
    объекта этого подтипа неизвестен на этапе компиляции и вычисляется
    динамически, во время выполнения.

    .. code:: ada no_button project=Courses.Intro_To_Ada.Arrays.Indefinite_Subtypes

        with Ada.Text_IO; use Ada.Text_IO;

        procedure Indefinite_Subtypes is
            function Get_Number return Integer is
            begin
                return Integer'Value (Get_Line);
            end Get_Number;

           A : String := "Hello";
           --  Неопределённый подтип

           B : String (1 .. 5) := "Hello";
           --  Определённый подтип

           C : String (1 .. Get_Number);
           --  Неопределённый подтип
           --  Результат Get_Number вычисляется
           --  во время выполнения
        begin
           null;
        end Indefinite_Subtypes;

    Здесь атрибут :ada:`'Value` преобразует строку в целое число.

Возврат неограниченных массивов
-------------------------------

Функция может возвращать значение любого типа, даже если его размер неизвестен
на этапе компиляции. Точно так же параметры могут быть любого типа.

Например, следующая функция возвращает строку, длина которой заранее не
задана:

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Day_Name_1

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is

       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);

       function Get_Day_Name (Day : Days := Monday)
                              return String is
       begin
          return
            (case Day is
             when Monday    => "Monday",
             when Tuesday   => "Tuesday",
             when Wednesday => "Wednesday",
             when Thursday  => "Thursday",
             when Friday    => "Friday",
             when Saturday  => "Saturday",
             when Sunday    => "Sunday");
       end Get_Day_Name;

    begin
       Put_Line ("First day is "
                 & Get_Day_Name (Days'First));
    end Main;

Этот пример служит только для иллюстрации. У скалярных типов есть встроенный
атрибут :ada:`'Image`. Для любого значения перечислимого типа он возвращает
его имя в виде строки типа :ada:`String`. Например, результат
:ada:`Days'Image(Monday)` |mdash| :ada:`"MONDAY"`.

.. admonition:: В других языках

    В языках без сборщика мусора реализовать возврат объектов переменного
    размера довольно сложно. Поэтому C и C++ не позволяют напрямую возвращать
    такие массивы. Обычно программисту приходится явно выделять и освобождать
    память.

    При ручном управлении памятью легко ошибиться, когда приходит время
    освобождать неиспользуемую память. В Ada благодаря возможности возвращать
    объекты переменного размера в этом случае не требуется явно выделять
    память динамически. Так из программы исчезает один из потенциальных
    источников ошибок.

    В Rust принята модель C и C++, но с безопасной семантикой указателей.
    Динамическое выделение памяти при этом по-прежнему используется. В Ada
    реализация вправе выбрать любой способ, что иногда даёт выигрыш в
    производительности.

Объявление массивов (2)
-----------------------

Размер и границы массива могут определяться во время выполнения, но подтип его
элементов должен быть определённым и ограниченным.

Поэтому, если нужно объявить, например, массив строк, используемый для его
элементов подтип :ada:`String` должен иметь фиксированный размер.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Day_Name_2

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Days is
       type Days is (Monday, Tuesday, Wednesday,
                     Thursday, Friday,
                     Saturday, Sunday);

       subtype Day_Name is String (1 .. 2);
       --  Подтип строки заданной длины

       type Days_Name_Type is
         array (Days) of Day_Name;
       --       ^ Тип индекса
       --                ^ Тип элемента должен
       --                  быть определённым

       Names : constant Days_Name_Type :=
         ("Mo", "Tu", "We", "Th", "Fr", "Sa", "Su");
       --  Начальное значение задаём агрегатом
    begin
       for I in Names'Range loop
          Put_Line (Names (I));
       end loop;
    end Show_Days;

Отрезки массива
---------------

Последняя особенность массивов Ada, которую мы рассмотрим, |mdash| отрезки
массива. Отрезок массива (непрерывную последовательность элементов) можно
использовать в качестве имени или значения.

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Slices

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
        Buf : String := "Hello ...";

        Full_Name : String := "John Smith";
    begin
        Buf (7 .. 9) := "Bob";
        --  Внимание! Длина строки справа
        --  должна совпадать с длиной
        --  заменяемого отрезка.

        --  Выводит "Hello Bob"
        Put_Line (Buf);

         --  Выводит "Hi John"
        Put_Line ("Hi " & Full_Name (1 .. 4));
    end Main;

Как видно из примера, указав отрезок в левой части оператора присваивания,
можно заменить только часть массива.

Отрезок имеет тот же тип, что и сам массив, но другой подтип, ограниченный
границами отрезка.

.. attention::
    В Ada есть :arm:`многомерные массивы <3-6>`, которые в этом курсе не
    рассматриваются. Отрезки применимы только к одномерным массивам.

.. _Intro_Ada_Object_Renaming:

Переименование
--------------

Мы уже видели, как переименовать
:ref:`подпрограммы <Intro_Ada_Subprogram_Renaming>`,
:ref:`пакеты <Intro_Ada_Package_Renaming>` и
:ref:`компоненты записи <Intro_Ada_Record_Comp_Renaming>`. С помощью ключевого
слова :ada:`renames` можно дать дополнительное имя и объекту. Рассмотрим
пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Variable_Renaming

    package Measurements is

       subtype Degree_Celsius is Float;

       Current_Temperature : Degree_Celsius;

    end Measurements;

    with Ada.Text_IO;  use Ada.Text_IO;
    with Measurements;

    procedure Main is
       subtype Degrees is
         Measurements.Degree_Celsius;

       T : Degrees
             renames Measurements.Current_Temperature;
    begin
        T := 5.0;

        Put_Line (Degrees'Image (T));
        Put_Line (Degrees'Image
          (Measurements.Current_Temperature));

        T := T + 2.5;

        Put_Line (Degrees'Image (T));
        Put_Line (Degrees'Image
          (Measurements.Current_Temperature));
    end Main;

В этом примере мы объявляем переменную :ada:`T`, переименовывая объект
:ada:`Current_Temperature` из пакета :ada:`Measurements`. Запустив пример, вы
увидите, что :ada:`Current_Temperature` и её альтернативное имя :ada:`T` дают
одинаковые значения:

-  сначала 5.0,
-  после сложения 7.5.

Оба имени обозначают один и тот же объект.

Обратите внимание, что в этом примере :ada:`Degrees` служит псевдонимом
:ada:`Degree_Celsius`. Мы обсуждали этот приём
:ref:`ранее в курсе <Intro_Ada_Subtype_Aliases>`.

Переименование упрощает чтение кода со сложными индексами. Чтобы при каждом
обращении к определённым элементам массива не повторять индексные выражения,
достаточно дать этим элементам короткие имена. Рассмотрим пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Arrays.Reverse_Colors

    package Colors is

       type Color is (Black,
                      Red,
                      Green,
                      Blue,
                      White);

       type Color_Array is
         array (Positive range <>) of Color;

       procedure Reverse_It (X : in out Color_Array);

    end Colors;

    package body Colors is

       procedure Reverse_It (X : in out Color_Array)
       is
       begin
          for I in X'First ..
                   (X'Last + X'First) / 2
          loop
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

    with Colors; use Colors;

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

В этом примере в теле процедуры :ada:`Reverse_It` из пакета :ada:`Colors`
объявлены новые имена для двух элементов массива. Благодаря этому код самой
операции легко читается:

.. code-block:: ada

    begin
       Tmp     := X_Left;
       X_Left  := X_Right;
       X_Right := Tmp;
    end;

Сравните это с альтернативной версией без переименования:

.. code-block:: ada

    begin
       Tmp                      := X (I);
       X (I)                    := X (X'Last +
                                   X'First - I);
       X (X'Last + X'First - I) := Tmp;
    end;

.. raw:: latex

    \setlength{\parskip}{6pt plus 2pt}
