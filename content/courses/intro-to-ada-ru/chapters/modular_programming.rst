Модульное программирование
==========================

.. include:: ../../../global.txt

До сих пор наши примеры были простыми автономными подпрограммами. В Ada это
удобно, поскольку в зоне описания допускаются произвольные объявления.
Благодаря этому мы смогли объявлять типы и переменные прямо в телах главных
процедур.

Однако с ростом приложения такой подход быстро становится неудобным. Нам нужен
способ разбивать программу на самостоятельные модули.

Ada поощряет разделение программ на пакеты и подпакеты и предоставляет
программисту множество средств для организации кода.

Пакеты
------

Вот пример объявления пакета в Ada:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Week

    package Week is

       Mon : constant String := "Monday";
       Tue : constant String := "Tuesday";
       Wed : constant String := "Wednesday";
       Thu : constant String := "Thursday";
       Fri : constant String := "Friday";
       Sat : constant String := "Saturday";
       Sun : constant String := "Sunday";

    end Week;

А вот как им пользоваться.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Week

    with Ada.Text_IO; use Ada.Text_IO;
    with Week;
    --  Ссылка на пакет Week создаёт
    --  зависимость Main от Week

    procedure Main is
    begin
       Put_Line ("First day of the week is "
                 & Week.Mon);
    end Main;

Пакеты позволяют сделать код модульным, разбивая программу на части, каждая из
которых имеет самостоятельный смысл. Кроме того, отделение спецификации пакета
от его тела (которое мы увидим ниже) помогает сократить время компиляции.

Спецификатор контекста :ada:`with` указывает на зависимость. Тем не менее, как
видно в примере выше, при обращении к сущностям из пакета :ada:`Week` нам всё
ещё приходится указывать имя пакета в качестве префикса. Если бы мы добавили
спецификатор использования :ada:`use Week`, такой префикс уже не понадобился
бы.

Для доступа к сущностям из пакета используется та же точечная запись
:ada:`A.B`, что и для доступа к полям записи.

Спецификатор контекста :ada:`with` разрешается помещать *только* перед модулем
компиляции, то есть до зарезервированного слова (например, :ada:`procedure`),
которое отмечает начало модуля. В других местах он запрещён. Это правило
введено из методических соображений. Читатель должен сразу видеть, от каких
модулей зависит код.

.. admonition:: В других языках

    Внешне пакеты напоминают заголовочные файлы C и C++, но существенно
    отличаются от них по смыслу.

    - Первое и самое важное отличие состоит в том, что пакеты представляют
      собой механизм самого языка. В C подключение заголовочного файла
      директивой :c:`#include` выполняет препроцессор.

    - Отсюда следует, что конструкция :ada:`with` действует на уровне
      семантики. Указывая пакет в :ada:`with`, вы сообщаете компилятору о
      зависимости от определённого модуля. Подстановки текста в этом месте не
      происходит.

    - Поэтому смысл пакета не зависит от того, где на него сослались с помощью
      :ada:`with`. В C и C++ смысл включённого текста зависит от контекста, в
      котором появляется директива :c:`#include`.

      Это повышает эффективность как первоначальной, так и повторной
      компиляции. Средам разработки и другим инструментам проще получить точные
      сведения о семантике программы. В результате улучшаются сами инструменты,
      а код легче анализировать и человеку.

    Ещё одно важное преимущество спецификатора :ada:`with` в Ada по сравнению с
    директивой :c:`#include` состоит в том, что он не сохраняет состояния.
    Порядок спецификаторов :ada:`with` и :ada:`use` разрешается менять без
    побочных эффектов.

.. admonition:: В инструментарии GNAT

    Стандарт языка Ada не предписывает, как распределять пакеты по исходным
    файлам. В принципе, вы вправе поместить весь код в один файл или
    использовать собственные правила именования файлов. На практике у каждой
    реализации есть свои требования. В GNAT каждый модуль компиляции верхнего
    уровня должен находиться в отдельном файле. В нашем примере пакет
    :ada:`Week` будет в файле с расширением
    ``.ads`` (спецификация), а главная процедура :ada:`Main` |mdash| в файле с расширением ``.adb``
    (тело).

.. _Intro_Ada_Use_Clause:

Использование пакета
--------------------

Как мы видели выше, спецификатор контекста :ada:`with` указывает на зависимость
от другого пакета. Однако при каждом обращении к сущности из пакета :ada:`Week`
нам приходилось указывать полное имя пакета в качестве префикса. Чтобы сделать
все сущности пакета непосредственно видимыми в текущей области, достаточно
добавить спецификатор использования :ada:`use`.

Фактически мы пользовались спецификатором :ada:`use` почти с самого начала
курса.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Week

    with Ada.Text_IO; use Ada.Text_IO;
    --                ^ Все имена пакета
    --                  Ada.Text_IO видны
    --                  непосредственно.
    with Week;

    procedure Main is
       use Week;
       --  Все имена пакета Week видны
       --  непосредственно.
    begin
       Put_Line ("First day of the week is " & Mon);
    end Main;

Обратите внимание на две особенности этого примера.

- :ada:`Put_Line` |mdash| подпрограмма из пакета :ada:`Ada.Text_IO`. Мы
  обращаемся к ней непосредственно, поскольку указали этот пакет в
  спецификаторе :ada:`use` перед модулем :ada:`Main`.

- В отличие от спецификатора контекста :ada:`with`, спецификатор использования
  :ada:`use` разрешается помещать как перед модулем, так и в любой зоне
  описания. Во втором случае действие :ada:`use` ограничивается той лексической
  областью, в которой он находится.

Тело пакета
-----------

В приведённом выше простом примере пакет :ada:`Week` содержит только объявления
и не имеет тела. Здесь нет ошибки. Мы показали спецификацию пакета, а в ней
нельзя размещать тела подпрограмм. Их следует поместить в тело пакета.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Operations

    package Operations is

       --  Объявление
       function Increment_By
         (I    : Integer;
          Incr : Integer := 0) return Integer;

       function Get_Increment_Value return Integer;

    end Operations;

    package body Operations is

       Last_Increment : Integer := 1;

       function Increment_By
         (I    : Integer;
          Incr : Integer := 0) return Integer is
       begin
          if Incr /= 0 then
             Last_Increment := Incr;
          end if;

          return I + Last_Increment;
       end Increment_By;

       function Get_Increment_Value return Integer is
       begin
          return Last_Increment;
       end Get_Increment_Value;

    end Operations;

Обратите внимание, что тело функции :ada:`Increment_By` должно находиться в
теле пакета. Заодно мы можем поместить туда переменную :ada:`Last_Increment`,
сделав её недоступной для пользователей пакета :ada:`Operations`. Это наш
первый пример инкапсуляции.

Дело в том, что сущности, объявленные в теле пакета, видны *только* внутри
этого тела.

Следующий пример показывает, как косвенно используется переменная
:ada:`Last_Increment`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Operations

    with Ada.Text_IO; use Ada.Text_IO;
    with Operations;

    procedure Main is
       use Operations;

       I : Integer := 0;
       R : Integer;

       procedure Display_Update_Values is
          Incr : constant Integer :=
                   Get_Increment_Value;
       begin
          Put_Line (Integer'Image (I)
                    & " incremented by "
                    & Integer'Image (Incr)
                    & " is "
                    & Integer'Image (R));
          I := R;
       end Display_Update_Values;
    begin
       R := Increment_By (I);
       Display_Update_Values;
       R := Increment_By (I);
       Display_Update_Values;

       R := Increment_By (I, 5);
       Display_Update_Values;
       R := Increment_By (I);
       Display_Update_Values;

       R := Increment_By (I, 10);
       Display_Update_Values;
       R := Increment_By (I);
       Display_Update_Values;
    end Main;

.. _Intro_Ada_Child_Packages:

Дочерние пакеты
---------------

Пакеты позволяют создавать иерархии. Для этого служат дочерние пакеты, которые
расширяют возможности родительского пакета. Пример дочернего пакета нам уже
знаком |mdash| это :ada:`Ada.Text_IO`. Родительский пакет здесь называется
:ada:`Ada`, а дочерний |mdash| :ada:`Text_IO`. В предыдущих примерах мы
использовали процедуру :ada:`Put_Line` из дочернего пакета :ada:`Text_IO`.

.. admonition:: Важно

    Ada также поддерживает вложенные пакеты. Поскольку работать с ними бывает
    сложнее, мы рекомендуем пользоваться дочерними пакетами. Вложенные пакеты
    рассматриваются в углублённом курсе.

Для знакомства с дочерними пакетами вернёмся к нашему пакету :ada:`Week`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    package Week is

       Mon : constant String := "Monday";
       Tue : constant String := "Tuesday";
       Wed : constant String := "Wednesday";
       Thu : constant String := "Thursday";
       Fri : constant String := "Friday";
       Sat : constant String := "Saturday";
       Sun : constant String := "Sunday";

    end Week;

Чтобы создать дочерний пакет для :ada:`Week`, напишем следующий код.

.. code:: ada no_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages
    :class: ada-syntax-only

    package Week.Child is

       function Get_First_Of_Week return String;

    end Week.Child;

Здесь :ada:`Week` |mdash| родительский пакет, а :ada:`Child` |mdash| дочерний.
Приведём тело пакета :ada:`Week.Child`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    package body Week.Child is

       function Get_First_Of_Week return String is
       begin
          return Mon;
       end Get_First_Of_Week;

    end Week.Child;

В реализации функции :ada:`Get_First_Of_Week` мы обращаемся к строке :ada:`Mon`
напрямую, хотя она объявлена в родительском пакете :ada:`Week`. Здесь не нужно
писать :ada:`with Week`, потому что все элементы спецификации пакета
:ada:`Week`, в том числе :ada:`Mon`, :ada:`Tue` и другие, видны в дочернем
пакете :ada:`Week.Child`.

Теперь пакет :ada:`Week.Child` готов. Чтобы воспользоваться элементами этого
дочернего пакета в подпрограмме, достаточно написать :ada:`with Week.Child`.
Если мы хотим обращаться к ним напрямую, добавим :ada:`use Week.Child`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    with Ada.Text_IO; use Ada.Text_IO;
    with Week.Child;  use Week.Child;

    procedure Main is
    begin
       Put_Line ("First day of the week is "
                 & Get_First_Of_Week);
    end Main;

Дочерний пакет следующего уровня
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

До сих пор мы видели двухуровневую иерархию пакетов. Однако число уровней этим
не ограничено. Расширим иерархию предыдущего примера, объявив пакет
:ada:`Week.Child.Grandchild`. В этом случае :ada:`Week.Child` будет
родительским пакетом для :ada:`Grandchild`. Рассмотрим реализацию.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    package Week.Child.Grandchild is

       function Get_Second_Of_Week return String;

    end Week.Child.Grandchild;

    package body Week.Child.Grandchild is

       function Get_Second_Of_Week return String is
       begin
          return Tue;
       end Get_Second_Of_Week;

    end Week.Child.Grandchild;

Новым пакетом :ada:`Grandchild` воспользуемся в том же тестовом приложении.
Достаточно изменить спецификаторы :ada:`with` и :ada:`use` и вызов функции. Вот
обновлённый код.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    with Ada.Text_IO; use Ada.Text_IO;

    with Week.Child.Grandchild;
    use  Week.Child.Grandchild;

    procedure Main is
    begin
       Put_Line ("Second day of the week is "
                 & Get_Second_Of_Week);
    end Main;

И это тоже не предел. Мы могли бы продолжить иерархию, реализовав пакет
:ada:`Week.Child.Grandchild.Grand_grandchild`.

Несколько дочерних пакетов
~~~~~~~~~~~~~~~~~~~~~~~~~~

До сих пор у каждого родительского пакета был только один дочерний пакет.
Однако их бывает и несколько. Расширим предыдущий пример, добавив пакет
:ada:`Week.Child_2`.

.. code:: ada no_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages
    :class: ada-syntax-only

    package Week.Child_2 is

       function Get_Last_Of_Week return String;

    end Week.Child_2;

Теперь :ada:`Week` служит родительским пакетом и для :ada:`Child`, и для
:ada:`Child_2`. Таким образом, :ada:`Child_2` |mdash| один из дочерних пакетов
:ada:`Week`.

Приведём тело пакета :ada:`Week.Child_2`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    package body Week.Child_2 is

       function Get_Last_Of_Week return String is
       begin
          return Sun;
       end Get_Last_Of_Week;

    end Week.Child_2;

Теперь в тестовом приложении можно обратиться к обоим дочерним пакетам.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Child_Packages

    with Ada.Text_IO;  use Ada.Text_IO;
    with Week.Child;   use Week.Child;
    with Week.Child_2; use Week.Child_2;

    procedure Main is
    begin
       Put_Line ("First day of the week is "
                 & Get_First_Of_Week);
       Put_Line ("Last day of the week is "
                 & Get_Last_Of_Week);
    end Main;

Видимость
~~~~~~~~~

В предыдущем разделе мы видели, что элементы, объявленные в спецификации
родительского пакета, видны в дочернем пакете. Однако это не относится к
элементам, объявленным в теле родительского пакета.

Рассмотрим пакет :ada:`Book` и его дочерний пакет :ada:`Additional_Operations`.

.. code:: ada no_button project=Courses.Intro_To_Ada.Modular_Programming.Visibility
    :class: ada-syntax-only

    package Book is

       Title : constant String :=
         "Visible for my children";

       function Get_Title return String;

       function Get_Author return String;

    end Book;

    package Book.Additional_Operations is

       function Get_Extended_Title return String;

       function Get_Extended_Author return String;

    end Book.Additional_Operations;

Приведём тела обоих пакетов.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Visibility

    package body Book is

       Author : constant String :=
         "Author not visible for my children";

       function Get_Title return String is
       begin
          return Title;
       end Get_Title;

       function Get_Author return String is
       begin
          return Author;
       end Get_Author;

    end Book;

    package body Book.Additional_Operations is

       function Get_Extended_Title return String is
       begin
          return "Book Title: " & Title;
       end Get_Extended_Title;

       function Get_Extended_Author return String is
       begin
          --  Строка Author объявлена в теле
          --  пакета Book и здесь не видна.
          --  Поэтому такая запись недопустима
          --
          --  return "Book Author: " & Author;

          return "Book Author: Unknown";
       end Get_Extended_Author;

    end Book.Additional_Operations;

В реализации функции :ada:`Get_Extended_Title` мы используем константу
:ada:`Title` из родительского пакета :ada:`Book`. Однако, как отмечено в
комментариях к функции :ada:`Get_Extended_Author`, строка :ada:`Author`
объявлена в теле пакета :ada:`Book` и потому не видна в пакете
:ada:`Book.Additional_Operations`. Следовательно, обратиться к ней напрямую при
реализации функции :ada:`Get_Extended_Author` нельзя.

Чтобы получить эту строку в функции :ada:`Get_Extended_Author`, вызовем функцию
:ada:`Get_Author` из пакета :ada:`Book`. Тот же подход применим и к реализации
функции :ada:`Get_Extended_Title`. Вот изменённый код.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Modular_Programming.Visibility

    package body Book.Additional_Operations is

       function Get_Extended_Title return String is
       begin
          return "Book Title: " & Get_Title;
       end Get_Extended_Title;

       function Get_Extended_Author return String is
       begin
          return "Book Author: " & Get_Author;
       end Get_Extended_Author;

    end Book.Additional_Operations;

Вот простое тестовое приложение для указанных выше пакетов:

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Visibility

    with Ada.Text_IO; use Ada.Text_IO;

    with Book.Additional_Operations;
    use  Book.Additional_Operations;

    procedure Main is
    begin
       Put_Line (Get_Extended_Title);
       Put_Line (Get_Extended_Author);
    end Main;

Объявление сущностей в теле пакета |mdash| один из способов инкапсуляции в Ada.
Такие сущности видны только внутри тела пакета. Другие способы инкапсуляции мы
рассмотрим в главе :doc:`./privacy`.

.. _Intro_Ada_Package_Renaming:

Переименование
--------------

Ранее мы упоминали, что
:ref:`подпрограммы можно переименовывать <Intro_Ada_Subprogram_Renaming>`.
Пакеты тоже можно переименовывать, используя то же ключевое слово
:ada:`renames`. В следующем примере пакету :ada:`Ada.Text_IO` даётся имя
:ada:`TIO`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Rename_Text_IO

    with Ada.Text_IO;

    procedure Main is
       package TIO renames Ada.Text_IO;
    begin
       TIO.Put_Line ("Hello");
    end Main;

Короткие имена пакетов помогают сделать код более удобным для чтения. В
приведённом примере мы пишем :ada:`TIO.Put_Line` вместо длинного
:ada:`Ada.Text_IO.Put_Line`. Такой подход особенно полезен, когда мы обходимся
без спецификатора :ada:`use` и хотим избежать громоздких имён.

Переименовывать можно и отдельные подпрограммы и объекты внутри пакета.
Например, в предыдущем примере мы могли бы переименовать только процедуру
:ada:`Put_Line`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Modular_Programming.Rename_Put_Line

    with Ada.Text_IO;

    procedure Main is
       procedure Say (Something : String)
         renames Ada.Text_IO.Put_Line;
    begin
       Say ("Hello");
    end Main;

В этом примере мы дали процедуре :ada:`Put_Line` новое имя :ada:`Say`.
