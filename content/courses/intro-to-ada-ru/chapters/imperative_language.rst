Императивное программирование
=============================

.. include:: ../../../global.txt

.. raw:: latex

    \setlength{\parskip}{5.35pt plus 1pt minus .5pt}

Язык Ada поддерживает множество парадигм программирования, включая
объектно-ориентированное программирование и некоторые элементы функционального.
Однако в основе Ada лежит простой и стройный процедурный (императивный) язык,
подобный C или Pascal.

.. admonition:: В других языках

    Одно из важных отличий Ada от таких языков, как C, заключается в чётком
    разграничении операторов и выражений. Если в Ada использовать выражение
    там, где требуется оператор, программа не скомпилируется. Это правило
    помогает соблюдать полезный принцип программирования. Выражения
    предназначены для вычисления значений, и побочных эффектов в них следует
    избегать. Заодно правило предотвращает некоторые ошибки, например случайное
    использование знака равенства :ada:`=` вместо знака присваивания :ada:`:=`
    в операторе присваивания.

Здравствуй, мир!
----------------

Вот очень простая императивная программа на Ada.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet

    with Ada.Text_IO;

    procedure Greet is
    begin
       --  Выводим "Hello, World!" на экран
       Ada.Text_IO.Put_Line ("Hello, World!");
    end Greet;

Предположим, что текст программы хранится в исходном файле :file:`greet.adb`.

.. only:: builder_html

    Если мы скомпилируем программу с помощью GNAT и запустим полученный
    исполняемый файл, то увидим ожидаемый результат.

    .. code-block:: sh

        $ gprbuild greet.adb
        using project file [...]_default.gpr
        Compile
           [Ada]          greet.adb
        Bind
           [gprbind]      greet.bexch
           [Ada]          greet.ali
        Link
           [link]         greet.adb

         $ ./greet
        Hello, World!
         $

Обратим внимание на несколько особенностей этой программы.

-  Подпрограмма в Ada может быть либо процедурой, либо функцией. Процедура, как
   показано выше, при вызове не возвращает значения.

-  Спецификатор :ada:`with` используется для ссылки на внешние модули,
   необходимые процедуре. Он похож на
   ``import`` в разных языках и отчасти напоминает :c:`#include` в C и C++. Позже мы разберём его работу подробнее. Здесь мы подключаем модуль стандартной библиотеки |mdash| пакет :ada:`Ada.Text_IO`, который содержит процедуру :ada:`Put_Line`
   для вывода текста на экран.

-  Процедура :ada:`Greet` служит точкой входа в нашу первую программу. В
   отличие от C и C++, в Ada ей можно дать любое имя. Точку входа определяет
   программа сборки. В нашем простом примере утилита :program:`gprbuild` из
   комплекта GNAT использует для этого файл, переданный ей в качестве
   параметра.

-  :ada:`Put_Line` |mdash| такая же процедура, как и :ada:`Greet`, только
   объявлена она в модуле :ada:`Ada.Text_IO`. Это аналог функции :c:`printf`
   языка C.

-  Комментарии начинаются с :ada:`--` и продолжаются до конца строки.
   Специального синтаксиса для многострочных комментариев нет. Чтобы продолжить
   комментарий на следующей строке, в ней нужно снова поставить :ada:`--`.

.. code-block:: ada

    --  Начинаем комментарий на этой строке...
    --  и продолжаем его на следующей...

.. admonition:: В других языках

    Процедуры аналогичны функциям в C или C++ с типом результата :c:`void`.
    Позже мы увидим, как объявлять функции в Ada.

Немного изменим пример «Hello, World!».

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_2

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
    begin
       --  Выводим "Hello, World!" на экран
       Put_Line ("Hello, World!");
    end Greet;

В этой версии используется конструкция Ada, известная как спецификатор
использования (:ada:`use` clause). Она имеет вид :ada:`use` *имя-пакета*. Как
видно из вызова :ada:`Put_Line`, теперь к сущностям из указанного пакета можно
обращаться напрямую, без префикса в виде имени пакета с точкой.


.. _Intro_Ada_If_Statement:

Условный оператор
-----------------

В этом разделе мы разберём условный оператор :ada:`if` и познакомимся с другими
основными средствами языка, включая целочисленный ввод-вывод, объявления данных
и виды параметров подпрограмм.

По форме и назначению оператор :ada:`if` в Ada выглядит вполне привычно.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Imperative_Language.Check_Positive

    with Ada.Text_IO;         use Ada.Text_IO;
    with Ada.Integer_Text_IO; use Ada.Integer_Text_IO;

    procedure Check_Positive is
       N : Integer;
    begin
       --  Выводим строку
       Put ("Enter an integer value: ");

       --  Считываем целое число
       Get (N);

       if N > 0 then
          --  Выводим целое число
          Put (N);
          Put_Line (" is a positive number");
       end if;
    end Check_Positive;

В простейшей форме оператор :ada:`if` состоит из зарезервированного слова
:ada:`if`, условия (выражения с логическим значением), зарезервированного слова
:ada:`then` и непустой последовательности операторов. Эта последовательность
(ветвь :ada:`then`) выполняется, если условие истинно. Завершается конструкция
словами :ada:`end if`.

В этом примере мы объявляем целочисленную переменную :ada:`N`, запрашиваем у
пользователя целое число и проверяем, положительно ли оно. Если да, процедура
выводит число, а за ним строку «is a positive number» («является положительным
числом»). В противном случае после ввода числа процедура ничего не выводит.

:ada:`Integer` |mdash| предопределённый целочисленный тип со знаком. Его
диапазон зависит от архитектуры компьютера. На современных процессорах для
представления значений :ada:`Integer` обычно отводится 32 разряда с учётом
знака.

Пример иллюстрирует основные операции целочисленного ввода-вывода. Их выполняют
подпрограммы из предопределённого пакета :ada:`Ada.Integer_Text_IO`. Процедура
:ada:`Get` считывает число с клавиатуры, а :ada:`Put` выводит целое число на
экран.

Немного изменим пример, добавив в оператор :ada:`if` ветвь :ada:`else`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Imperative_Language.Check_Positive_2

    with Ada.Text_IO;         use Ada.Text_IO;
    with Ada.Integer_Text_IO; use Ada.Integer_Text_IO;

    procedure Check_Positive is
       N : Integer;
    begin
       --  Выводим строку
       Put ("Enter an integer value: ");

       --  Считываем целое число
       Get (N);

       --  Выводим целое число
       Put (N);

       if N > 0 then
          Put_Line (" is a positive number");
       else
          Put_Line (" is not a positive number");
       end if;
    end Check_Positive;

В этом примере, если введённое число неположительно, программа выводит его
значение, а за ним строку «is not a positive number» («не является
положительным числом»).

Последний вариант иллюстрирует оператор :ada:`if` с несколькими ветвями
:ada:`elsif`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Imperative_Language.Check_Direction

    with Ada.Text_IO;         use Ada.Text_IO;
    with Ada.Integer_Text_IO; use Ada.Integer_Text_IO;

    procedure Check_Direction is
       N : Integer;
    begin
       Put ("Enter an integer value: ");
       Get (N);
       Put (N);

       if N = 0 or N = 360 then
          Put_Line (" is due north");
       elsif N in 1 .. 89 then
          Put_Line (" is in the northeast quadrant");
       elsif N = 90 then
          Put_Line (" is due east");
       elsif N in 91 .. 179 then
          Put_Line (" is in the southeast quadrant");
       elsif N = 180 then
          Put_Line (" is due south");
       elsif N in 181 .. 269 then
          Put_Line (" is in the southwest quadrant");
       elsif N = 270 then
          Put_Line (" is due west");
       elsif N in 271 .. 359 then
          Put_Line (" is in the northwest quadrant");
       else
          Put_Line (" is not in the range 0..360");
       end if;
    end Check_Direction;

В этом примере программа ожидает от пользователя целое число от 0 до 360
включительно и показывает, какому квадранту или оси соответствует введённое
значение. Операция :ada:`in` в Ada проверяет, принадлежит ли скалярное значение
указанному диапазону, и возвращает логический результат. Позже мы решим ту же
задачу более эффективным способом с помощью оператора выбора :ada:`case`.

Там, где в Ada используется ключевое слово :ada:`elsif`, в C и C++ понадобились
бы вложенные блоки :ada:`else .. if`. Ещё одно отличие Ada |mdash| явное
завершение условного оператора словами :ada:`end if`. Благодаря этому не
возникает проблема «висячего else» (dangling else).


.. _Intro_Ada_Loop_Statement:

Циклы
-----

В Ada есть три формы записи цикла. По сравнению с циклом for в C, Java или
JavaScript каждая из них имеет более простые синтаксис и семантику, что
соответствует философии Ada.

Циклы for
~~~~~~~~~

Первая форма |mdash| цикл :ada:`for`, который позволяет перебрать значения
дискретного диапазона.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_5a

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet_5a is
    begin
       for I in 1 .. 5 loop
          --  Вызов процедуры Put_Line
          Put_Line ("Hello, World!"
                      & Integer'Image (I));
          --        ^ Параметр процедуры
       end loop;
    end Greet_5a;

.. only:: builder_html

    Исполнение этой процедуры дает следующий результат:

    .. code-block:: sh

       Hello, World! 1
       Hello, World! 2
       Hello, World! 3
       Hello, World! 4
       Hello, World! 5

Несколько моментов, которые следует отметить:

-  :ada:`1 .. 5` |mdash| дискретный диапазон от :ada:`1` до :ada:`5`
   включительно.

-  В теле цикла параметр :ada:`I` (имя произвольное) принимает значения из
   этого диапазона.

-  Параметр :ada:`I` локален для цикла, поэтому за пределами цикла ссылаться на
   :ada:`I` нельзя.

-  Хотя значение :ada:`I` увеличивается на каждой итерации, с точки зрения
   программы это константа. Если вы попытаетесь изменить её значение,
   компилятор отклонит программу.

.. _Intro_Ada_Image_Attribute:

-  :ada:`Integer'Image` |mdash| функция, которая принимает целое число и
   преобразует его в строку типа :ada:`String`. Это пример языковой
   конструкции, известной как *атрибут*. Атрибуты обозначаются апострофом
   :ada:`'`. Позже мы рассмотрим их подробнее.

-  Символ :ada:`&` обозначает операцию конкатенации строк.

-  Слова :ada:`end loop` обозначают конец цикла.

Шаг цикла равен 1 при движении вперёд и −1 при движении назад. Чтобы перебрать
значения диапазона в обратном порядке, используйте ключевое слово
:ada:`reverse`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_5a_Reverse

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet_5a_Reverse is
    begin
       for I in reverse 1 .. 5 loop
          Put_Line ("Hello, World!"
                    & Integer'Image (I));
       end loop;
    end Greet_5a_Reverse;

.. only:: builder_html

    Исполнение этой процедуры дает следующий результат:

    .. code-block:: sh

       Hello, World! 5
       Hello, World! 4
       Hello, World! 3
       Hello, World! 2
       Hello, World! 1

Границы диапазона в цикле :ada:`for` могут вычисляться во время выполнения
программы. Они вычисляются один раз, до выполнения тела цикла. Если верхняя
граница меньше нижней, цикл не выполнится ни разу. Это относится и к циклам с
:ada:`reverse`. Поэтому следующий пример ничего не выводит.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_No_Op

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet_No_Op is
    begin
       for I in reverse 5 .. 1 loop
          Put_Line ("Hello, World!"
                    & Integer'Image (I));
       end loop;
    end Greet_No_Op;

У цикла :ada:`for` есть и более общая форма, о которой мы поговорим позже.

.. _Intro_Ada_Bare_Loops:

Простой цикл
~~~~~~~~~~~~

Простой цикл лежит в основе всех остальных циклов Ada.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_5b

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet_5b is
       --  Объявление переменной
       I : Integer := 1;
       --  ^ Тип
       --             ^ Начальное значение
    begin
       loop
          Put_Line ("Hello, World!"
                    & Integer'Image (I));

          --  Оператор выхода из цикла
          exit when I = 5;
          --        ^ Логическое условие

          --  Присваивание
          I := I + 1;
          --  Для увеличения переменной на единицу
          --  нет краткой записи I++
       end loop;
    end Greet_5b;

Этот пример даёт тот же результат, что и показанная ранее процедура
:ada:`Greet_5a`.

Разберём несколько особенностей этого примера.

-  Мы объявили переменную с именем :ada:`I` между :ada:`is` и :ada:`begin`.
   Этот участок кода представляет собой *зону описания*. В Ada зона описания
   чётко отделена от последовательности операторов подпрограммы. В зоне
   описания допустимы объявления, но использовать объявление в качестве
   оператора нельзя.

-  Простой цикл начинается с ключевого слова :ada:`loop` и, как любой другой
   цикл, завершается сочетанием ключевых слов :ada:`end loop`. Сам по себе
   такой цикл бесконечен. Выйти из него позволяет оператор :ada:`exit`.

-  Для присваивания используется знак :ada:`:=`, для проверки на равенство
   |mdash| знак :ada:`=`. Перепутать их не удастся. Как уже отмечалось, в Ada
   операторы и выражения различаются, и выражение не может служить оператором.


Циклы while
~~~~~~~~~~~

Последняя форма цикла в Ada |mdash| цикл :ada:`while`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_5c

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet_5c is
       I : Integer := 1;
    begin
       --  Условие должно иметь логический
       --  тип (целые числа недопустимы).
       --  Операция "<=" даёт логическое значение
       while I <= 5 loop
          Put_Line ("Hello, World!"
                    & Integer'Image (I));

          I := I + 1;
       end loop;
    end Greet_5c;

Условие проверяется перед каждой итерацией. Если оно ложно, цикл завершается.

Программа даёт тот же результат, что и предыдущие примеры.

.. admonition:: В других языках

    Условие цикла :ada:`while` в Ada трактуется иначе, чем в языках семейства
    C. Оно должно иметь логическое значение, иначе компилятор отклонит
    программу. Нельзя указать в качестве условия целое число в расчёте на то,
    что ненулевое значение будет означать :ada:`True`, а ноль |mdash|
    :ada:`False`.


.. _Intro_Ada_Case_Statement:

Оператор выбора
---------------

Оператор выбора :ada:`case` в Ada похож на оператор :c:`switch` в C и C++, но
имеет несколько важных отличий.

Вернёмся к программе, в которой мы использовали оператор :ada:`if`, и перепишем
её с помощью оператора выбора.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Imperative_Language.Check_Direction_2

    with Ada.Text_IO;         use Ada.Text_IO;
    with Ada.Integer_Text_IO; use Ada.Integer_Text_IO;

    procedure Check_Direction is
       N : Integer;
    begin
       loop
          Put ("Enter an integer value: ");
          Get (N);
          Put (N);

          case N is
             when 0 | 360 =>
                Put_Line
                  (" is due north");
             when 1 .. 89 =>
                Put_Line
                  (" is in the northeast quadrant");
             when 90 =>
                Put_Line
                  (" is due east");
             when 91 .. 179 =>
                Put_Line
                  (" is in the southeast quadrant");
             when 180 =>
                Put_Line
                  (" is due south");
             when 181 .. 269 =>
                Put_Line
                  (" is in the southwest quadrant");
             when 270 =>
                Put_Line
                  (" is due west");
             when 271 .. 359 =>
                Put_Line
                  (" is in the northwest quadrant");
             when others =>
                Put_Line
                  (" Au revoir");
                exit;
          end case;
       end loop;
    end Check_Direction;

Эта программа в цикле запрашивает целое число. Если число входит в диапазон
:ada:`0 .. 360`, программа показывает соответствующий квадрант или ось. При
вводе числа за пределами этого диапазона программа выводит прощальное сообщение
и завершает цикл, а вместе с ним и работу программы.

Оператор выбора даёт тот же результат, что и условный оператор в предыдущем
примере, но зачастую работает эффективнее, поскольку не требует нескольких
последовательных проверок принадлежности диапазону.

Отметим несколько особенностей оператора выбора в Ada.

-  Выражение выбора (здесь переменная :ada:`N`) должно иметь дискретный тип, то
   есть целочисленный или перечислимый. Позже мы подробнее рассмотрим
   :ref:`дискретные типы <Intro_Ada_What_Is_A_Type>`.

-  Каждому возможному значению выражения выбора должна соответствовать ровно
   одна ветвь оператора :ada:`case`. Компилятор проверяет это условие.

-  В ветви можно указать одно значение, например :ada:`0`, диапазон значений,
   например :ada:`1 .. 89`, или любую их комбинацию с разделителем ``|``.

-  Необязательная последняя ветвь с ключевым словом :ada:`others` охватывает
   все значения, не включённые в предыдущие ветви.

-  Сначала вычисляется выражение выбора, затем управление передаётся
   последовательности операторов в той единственной ветви, которая
   соответствует полученному значению.

-  После завершения выбранной ветви выполнение продолжается за :ada:`end case`.
   В отличие от C, перехода к следующей ветви не происходит. Поэтому в Ada нет
   необходимости в операторе :c:`break`, и такого оператора в языке нет.


Зоны описания
-------------

Как уже упоминалось, в Ada синтаксически чётко разграничены объявления, которые
вводят имена сущностей программы, и операторы, которые выполняют действия.
Участки программы, где допускаются объявления, называются зонами описания.

В любой подпрограмме участок кода между :ada:`is` и :ada:`begin` является зоной
описания. Здесь объявляют переменные, константы, типы, вложенные подпрограммы и
другие сущности.

В предыдущем разделе мы кратко упоминали объявления переменных. Рассмотрим
простой пример, в котором объявим целочисленную переменную :ada:`X` в зоне
описания, присвоим ей начальное значение и прибавим к нему единицу.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Variable_Declaration

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
       X : Integer;
    begin
       X := 0;
       Put_Line ("The initial value of X is "
                 & Integer'Image (X));

       Put_Line ("Performing operation on X...");
       X := X + 1;

       Put_Line ("The value of X now is "
                 & Integer'Image (X));
    end Main;

Теперь рассмотрим пример вложенной процедуры.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Nested_Procedure

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
       procedure Nested is
       begin
          Put_Line ("Hello World");
       end Nested;
    begin
       Nested;
       --  Вызов процедуры Nested
    end Main;

.. _Intro_Ada_Block_Statement:

Объявление нельзя использовать в качестве оператора. Если вам нужно объявить
локальную переменную среди операторов, введите новую зону описания с помощью
блочного оператора.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Imperative_Language.Greet_6

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Greet is
    begin
       loop
          Put_Line ("Please enter your name: ");

          declare
             Name : String := Get_Line;
             --               ^ Вызов функции
             --                 Get_Line
          begin
             exit when Name = "";
             Put_Line ("Hi " & Name & "!");
          end;

          --  Здесь имя Name недоступно
       end loop;

      Put_Line ("Bye!");
    end Greet;

.. attention::

    Функция :ada:`Get_Line` считывает введённые пользователем данные и
    возвращает результат в виде строки. По назначению она отчасти напоминает
    функцию :c:`scanf` в C.

    Тип возвращаемого значения :ada:`String`, как мы увидим позже, представляет
    собой
    :ref:`неограниченный тип массива <Intro_Ada_Unconstrained_Array_Types>`.
    Пока отметим лишь, что если длина переменной типа :ada:`String` заранее
    неизвестна, её нужно инициализировать при объявлении.

Условные выражения
------------------

В Ada 2012 появились выражения, аналогичные условным операторам :ada:`if` и
:ada:`case`.

Выражение if
~~~~~~~~~~~~

Вот другой вариант одного из предыдущих примеров. Заменим оператор :ada:`if`
выражением :ada:`if`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Imperative_Language.Check_Positive

    with Ada.Text_IO;         use Ada.Text_IO;
    with Ada.Integer_Text_IO; use Ada.Integer_Text_IO;

    procedure Check_Positive is
       N : Integer;
    begin
       Put ("Enter an integer value: ");
       Get (N);
       Put (N);

       declare
          S : constant String :=
            (if N > 0
               then " is a positive number"
               else " is not a positive number");
       begin
          Put_Line (S);
       end;
    end Check_Positive;

В зависимости от значения :ada:`N` выражение :ada:`if` даёт одну из двух строк.
Эта строка служит начальным значением локальной константы :ada:`S`.

Выражения :ada:`if` в Ada похожи на операторы :ada:`if`. Однако у выражений
есть несколько особенностей.

-  Выражения во всех ветвях должны иметь один и тот же тип.

-  Всё выражение *обязательно* заключают в круглые скобки, если оно ещё не
   окружено ими.

-  Ветвь :ada:`else` обязательна, за исключением случая, когда за :ada:`then`
   следует логическое выражение. В этом случае отсутствие ветви :ada:`else`
   равносильно записи :ada:`else True`.

Вот еще один пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Even_Odd

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
    begin
       for I in 1 .. 10 loop
          Put_Line (if I mod 2 = 0
                      then "Even"
                      else "Odd");
       end loop;
    end Main;

Программа выводит десять строк, в которых чередуются слова «Odd» («нечётное») и
«Even» («чётное»).


Выражение case
~~~~~~~~~~~~~~

Наряду с выражениями :ada:`if` в Ada существуют и выражения :ada:`case`.
Работают они так, как и следовало ожидать.

.. code:: ada run_button project=Courses.Intro_To_Ada.Imperative_Language.Case_Expression

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Main is
    begin
       for I in 1 .. 10 loop
          Put_Line
            (case I is
             when 1 | 3 | 5 | 7 | 9  => "Odd",
             when 2 | 4 | 6 | 8 | 10 => "Even");
       end loop;
    end Main;

Программа даёт тот же результат, что и в предыдущем примере.

Синтаксис отличается от синтаксиса оператора :ada:`case` тем, что ветви
разделяются запятыми.

.. raw:: latex

    \setlength{\parskip}{6pt plus 2pt}
