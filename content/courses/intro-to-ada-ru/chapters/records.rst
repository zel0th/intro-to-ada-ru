Записи
======

.. include:: ../../../global.txt

До сих пор мы встречались только с типами, значения которых неделимы. Каждый
экземпляр такого типа представляет собой единый элемент данных. Теперь
рассмотрим первый составной тип |mdash| запись.

Записи позволяют составлять значения из значений других типов. Каждому из них
присваивается имя. Пара из имени и значения определённого типа называется
полем или компонентой записи.

.. _Intro_Ada_Record_Type_Declaration:

Объявление типа записи
----------------------

Вот пример простого объявления записи:

.. code-block:: ada

    type Date is record
       --  Здесь объявляются
       --  компоненты записи
       Day   : Integer range 1 .. 31;
       Month : Months;
       --  Для полей можно задать
       --  дополнительные ограничения
       Year  : Integer range 1 .. 3000;
    end record;

Объявления полей во многом похожи на объявления переменных, только находятся
внутри определения записи. Как и при объявлении переменной, при указании
подтипа поля допустимы дополнительные ограничения.

.. code-block:: ada

    type Date is record
       Day   : Integer range 1 .. 31;
       Month : Months := January;
       --  У поля есть значение по умолчанию
       Year  : Integer range 1 .. 3000 := 2012;
       --                                 ^^^^
       --                              По умолчанию
    end record;

.. _Intro_Ada_Record_Default_Values:

Компоненты записи могут иметь значения по умолчанию. При объявлении переменной
типа записи такие поля автоматически получают заданные значения. Значение по
умолчанию задаётся любым выражением соответствующего типа и может вычисляться
во время выполнения.

В следующих разделах этой главы мы увидим, как использовать типы записей.
Подробнее о записях мы поговорим
:doc:`в отдельной главе <./more_about_records>`.

.. _Intro_Ada_Record_Aggregates:

Агрегаты
--------

.. code-block:: ada

    --  Компоненты заданы позиционно
    Ada_Birthday    : Date := (10, December, 1815);

    --  Компоненты заданы по имени
    Leap_Day_2020   : Date := (Day   => 29,
                               Month => February,
                               Year  => 2020);
    --                         ^ По имени

В примере выше показана удобная форма записи значений. Она называется
агрегатной записью, а сама конструкция |mdash| *агрегатом*. По ходу курса мы
встретим агрегаты в разных контекстах. Здесь агрегат служит для инициализации
записи.

Агрегат |mdash| это список значений, разделённых запятыми и заключённых в
круглые скобки. Агрегат допустим везде, где ожидается значение записи.

Значения компонент задают позиционно, как в примере :ada:`Ada_Birthday`, или
по имени, как в :ada:`Leap_Day_2020`. Оба способа разрешено сочетать, но все
позиционные значения должны предшествовать именованным.

Извлечение компонент
--------------------

Для доступа к компонентам экземпляра записи служит операция извлечения
компоненты. Её обозначают точкой. Например, если объявить переменную
:ada:`Some_Day` описанного выше типа :ada:`Date`, то для доступа к компоненте
:ada:`Year` достаточно написать :ada:`Some_Day.Year`.

Рассмотрим пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Records.Record_Selection

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Record_Selection is

       type Months is
         (January, February, March, April,
          May, June, July, August, September,
          October, November, December);

       type Date is record
          Day   : Integer range 1 .. 31;
          Month : Months;
          Year  : Integer range 1 .. 3000 := 2032;
       end record;

       procedure Display_Date (D : Date) is
       begin
          Put_Line ("Day:" & Integer'Image (D.Day)
                    & ", Month: "
                    & Months'Image (D.Month)
                    & ", Year:"
                    & Integer'Image (D.Year));
       end Display_Date;

       Some_Day : Date := (1, January, 2000);

    begin
       Display_Date (Some_Day);

       Put_Line ("Changing year...");
       Some_Day.Year := 2001;

       Display_Date (Some_Day);
    end Record_Selection;

Как видно из примера, точечная запись позволяет и прочитать, и изменить
значение компоненты. Когда мы используем :ada:`D.Year` в вызове
:ada:`Put_Line`, мы читаем значение, хранящееся в этой компоненте. Оператор
присваивания :ada:`Some_Day.Year := 2001` заменяет прежнее значение компоненты
:ada:`Year` переменной :ada:`Some_Day`.

.. _Intro_Ada_Record_Comp_Renaming:

Переименование
--------------

В предыдущих главах мы обсуждали переименование
:ref:`подпрограмм <Intro_Ada_Subprogram_Renaming>` и
:ref:`пакетов <Intro_Ada_Package_Renaming>`. Переименовывать можно и компоненты записи.
Чтобы каждый раз не писать полное имя компоненты с точкой, достаточно объявить
для неё псевдоним. Это помогает, например, упростить реализацию подпрограммы.

Чтобы переименовать компоненту записи, используем ключевое слово
:ada:`renames` в объявлении переменной. Например:

.. code-block:: ada

    Some_Day : Date;
    Y        : Integer renames Some_Day.Year;

Здесь :ada:`Y` |mdash| псевдоним. Обращаясь к :ada:`Y`, мы в действительности
обращаемся к компоненте :ada:`Year` переменной :ada:`Some_Day`.

Давайте рассмотрим полный пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Records.Record_Component_Renaming

    package Dates is

       type Months is
         (January, February, March, April,
          May, June, July, August, September,
          October, November, December);

       type Date is record
          Day   : Integer range 1 .. 31;
          Month : Months;
          Year  : Integer range 1 .. 3000 := 2032;
       end record;

       procedure Increase_Month
        (Some_Day : in out Date);

       procedure Display_Month
         (Some_Day : Date);

    end Dates;

    with Ada.Text_IO; use Ada.Text_IO;

    package body Dates is

       procedure Increase_Month
         (Some_Day : in out Date)
       is
          --  Переименовываем компоненты
          --  записи типа Date
          M : Months  renames Some_Day.Month;
          Y : Integer renames Some_Day.Year;

          --  Переименовываем функцию
          --  для перечисления Months
          function Next (M : Months)
                         return Months
            renames Months'Succ;
       begin
          if M = December then
             M := January;
             Y := Y + 1;
          else
             M := Next (M);
          end if;
       end Increase_Month;

       procedure Display_Month
         (Some_Day : Date)
       is
          --  Переименовываем компоненты
          --  записи типа Date
          M : Months  renames Some_Day.Month;
          Y : Integer renames Some_Day.Year;
       begin
          Put_Line ("Month: "
                    & Months'Image (M)
                    & ", Year:"
                    & Integer'Image (Y));
       end Display_Month;

    end Dates;

    with Ada.Text_IO; use Ada.Text_IO;
    with Dates;       use Dates;

    procedure Main is
       D : Date := (1, January, 2000);
    begin
       Display_Month (D);

       Put_Line ("Increasing month...");
       Increase_Month (D);

       Display_Month (D);
    end Main;

В теле процедуры :ada:`Increase_Month` мы переименовали две компоненты записи
типа :ada:`Date`. Теперь вместо :ada:`Some_Day.Month` и :ada:`Some_Day.Year`
достаточно написать :ada:`M` и :ada:`Y`.

Обратите внимание, что функция :ada:`Months'Succ`, которая возвращает
следующий месяц, тоже получила новое имя |mdash| :ada:`Next`.
