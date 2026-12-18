.. _Intro_Ada_Course_Privacy:

Изоляция
========

.. include:: ../../../global.txt

Один из основных принципов модульного и объектно-ориентированного
программирования |mdash|
:wikipedia:`инкапсуляция <Encapsulation_(computer_programming)>`.

Вкратце, инкапсуляция означает, что разработчик программного
обеспечения отделяет общедоступный интерфейс подсистемы
от её внутренней реализации.

Это касается не только библиотек программного обеспечения, но и
всех случаев, когда используются абстракции.

В этом отношении Ada несколько отличается от большинства
объектно-ориентированных языков. Границы инкапсуляции здесь, как
правило, проходят по границам пакетов.

Простейшая инкапсуляция
-----------------------

.. code:: ada compile_button project=Courses.Intro_To_Ada.Privacy.Encapsulate
    :class: ada-expect-compile-error

    package Encapsulate is
       procedure Hello;

    private

       procedure Hello2;
       --  Не видна из внешних модулей
    end Encapsulate;

    with Ada.Text_IO; use Ada.Text_IO;

    package body Encapsulate is

       procedure Hello is
       begin
          Put_Line ("Hello");
       end Hello;

       procedure Hello2 is
       begin
          Put_Line ("Hello #2");
       end Hello2;

    end Encapsulate;

    with Encapsulate;

    procedure Main is
    begin
       Encapsulate.Hello;
       Encapsulate.Hello2;
       --  Ошибка: процедура Hello2 не видна
    end Main;

Абстрактные типы данных
-----------------------

Если инкапсуляция действует на уровне пакета, то как скрыть
детали реализации отдельного типа? В Ada это делается так:

.. code:: ada no_button project=Courses.Intro_To_Ada.Privacy.Stacks
    :class: ada-syntax-only

    package Stacks is
       type Stack is private;
       --  Личный тип. На детали его реализации
       --  полагаться нельзя. Доступны только
       --  присваивание и проверка на равенство.

       procedure Push (S   : in out Stack;
                       Val :        Integer);
       procedure Pop (S   : in out Stack;
                      Val :    out Integer);
    private

       subtype Stack_Index is
         Natural range 1 .. 10;

       type Content_Type is
         array (Stack_Index) of Natural;

       type Stack is record
          Top     : Stack_Index;
          Content : Content_Type;
       end record;
    end Stacks;

    package body Stacks is

       procedure Push (S   : in out Stack;
                       Val :        Integer) is
       begin
          --  Реализации пока нет!
          null;
       end Push;

       procedure Pop (S   : in out Stack;
                      Val :    out Integer) is
       begin
          --  Заглушка!
          Val := 0;
       end Pop;

    end Stacks;

В приведённом выше примере мы объявляем тип стека в общедоступной
части пакета (в Ada её называют *видимым разделом* спецификации пакета),
но конкретное представление этого типа скрыто.

Представление типа мы определяем в личном разделе. Там же удобно
объявлять другие, *вспомогательные* типы для описания нашего
основного общедоступного типа. В Ada вспомогательные типы
используются довольно часто.

Несколько слов о терминологии:

-  То, как выглядит тип стека :ada:`Stack` в видимом разделе, называется
   частичным представлением типа. Оно доступно клиентам.

-  То, как выглядит тип стека :ada:`Stack` в личном разделе или теле
   пакета, называется полным представлением типа. Оно доступно
   разработчикам пакета.

С точки зрения клиента (модуля, указывающего пакет в :ada:`with`)
важен только видимый раздел. О существовании личного раздела
клиенту можно вообще не знать. Таким образом, всю нужную ему часть
спецификации легко прочитать подряд.

.. code-block:: ada

    --  Клиенту не нужно читать личный раздел
    package Stacks is
       type Stack is private;

       procedure Push (S   : in out Stack;
                       Val :        Integer);
       procedure Pop (S   : in out Stack;
                      Val :    out Integer);
    private
       ...
    end Stacks;

А вот как будет использоваться пакет :ada:`Stacks`:

.. code-block:: ada

    --  Пример использования
    with Stacks; use Stacks;

    procedure Test_Stack is
       S : Stack;
       Res : Integer;
    begin
       Push (S, 5);
       Push (S, 7);
       Pop (S, Res);
    end Test_Stack;

.. _Intro_Ada_Limited_Types:

Лимитируемые типы
-----------------

В Ada можно объявить *лимитируемый тип*, для которого операции
присваивания и сравнения не предоставляются автоматически.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Privacy.Limited_Stacks
    :class: ada-expect-compile-error

    package Stacks is
       type Stack is limited private;
       --  Нет ни присваивания, ни сравнения.

       procedure Push (S   : in out Stack;
                       Val :        Integer);
       procedure Pop (S   : in out Stack;
                      Val :    out Integer);
    private
       subtype Stack_Index is
         Natural range 1 .. 10;

       type Content_Type is
         array (Stack_Index) of Natural;

       type Stack is limited record
          Top     : Stack_Index;
          Content : Content_Type;
       end record;
    end Stacks;

    package body Stacks is

       procedure Push (S   : in out Stack;
                       Val :        Integer) is
       begin
          --  Реализации пока нет!
          null;
       end Push;

       procedure Pop (S   : in out Stack;
                      Val :    out Integer) is
       begin
          --  Заглушка!
          Val := 0;
       end Pop;

    end Stacks;

    with Stacks; use Stacks;

    procedure Main is
       S, S2 : Stack;
    begin
       S := S2;
       --  Ошибка: у S лимитируемый тип.
    end Main;

Это полезно, например, для тех типов данных, для которых встроенная
операция присваивания даёт неверный результат. Так бывает, когда
требуется глубокое копирование.

Для лимитируемых типов Ada позволяет определить операторы сравнения
:ada:`=` и :ada:`/=`, а для нелимитируемых |mdash| переопределить
встроенные операторы.

В Ada также можно задать особые правила присваивания с помощью
:arm:`контролируемых типов <7-6>`. Однако в некоторых случаях
присваивание просто не имеет смысла. Например, тип :ada:`File_Type`
из пакета :ada:`Ada.Text_IO` объявлен как лимитируемый. Поэтому
компилятор отклонит любую попытку присвоить один файл другому.

Дочерние пакеты и изоляция
--------------------------

В :ref:`разделе о дочерних пакетах <Intro_Ada_Child_Packages>` мы уже
видели, что у пакета бывают дочерние пакеты. В них важную роль
играет изоляция. Рассмотрим некоторые правила изоляции, действующие
для дочерних пакетов.

Хотя личный раздел пакета :ada:`P` предназначен для сокрытия
информации, из некоторых частей дочернего пакета :ada:`P.C` он
доступен. Там объявлениями из личного раздела :ada:`P` можно
пользоваться так, как если бы они находились в видимом разделе
его спецификации. Точнее, доступ к личному разделу :ada:`P` имеют
тело :ada:`P.C` и личный раздел спецификации :ada:`P.C`. Из видимого
же раздела спецификации :ada:`P.C` доступен только видимый раздел
спецификации :ada:`P`. Сведём эти правила в таблицу.

+-------------------------------+-------------------------------+
| Часть дочернего пакета        | Доступ к личному разделу      |
|                               | родительской спецификации     |
+===============================+===============================+
| Спецификация: видимый раздел  |                               |
+-------------------------------+-------------------------------+
| Спецификация: личный раздел   | |check|                       |
+-------------------------------+-------------------------------+
| Тело                          | |check|                       |
+-------------------------------+-------------------------------+

Посмотрим на примерах, как в дочерних пакетах устроен доступ
к личному разделу родительского пакета.

Сначала рассмотрим пример, в котором тело дочернего пакета
:ada:`P.C` имеет доступ к личному разделу спецификации родительского
пакета :ada:`P`. В одном из предыдущих примеров мы видели, что
процедуру :ada:`Hello2`, объявленную в личном разделе пакета
:ada:`Encapsulate`, нельзя вызвать из процедуры :ada:`Main`,
поскольку она там не видна. Однако на некоторые части дочерних
пакетов :ada:`Encapsulate` это ограничение не распространяется.
Например, в теле пакета :ada:`Encapsulate.Child` процедура
:ada:`Hello2` доступна. Её вызов мы видим в реализации процедуры
:ada:`Hello3` пакета :ada:`Child`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Privacy.Encapsulate_Child

    package Encapsulate is
       procedure Hello;

    private

       procedure Hello2;
       --  Не видна из внешних модулей,
       --  но видна в дочерних пакетах
    end Encapsulate;

    with Ada.Text_IO; use Ada.Text_IO;

    package body Encapsulate is

       procedure Hello is
       begin
          Put_Line ("Hello");
       end Hello;

       procedure Hello2 is
       begin
          Put_Line ("Hello #2");
       end Hello2;

    end Encapsulate;

    package Encapsulate.Child is

       procedure Hello3;

    end Encapsulate.Child;

    with Ada.Text_IO; use Ada.Text_IO;

    package body Encapsulate.Child is

       procedure Hello3 is
       begin
          --  Вызываем личную процедуру Hello2
          --  из родительского пакета
          Hello2;
          Put_Line ("Hello #3");
       end Hello3;

    end Encapsulate.Child;

    with Encapsulate.Child;

    procedure Main is
    begin
       Encapsulate.Child.Hello3;
    end Main;

Тот же механизм применяется к типам, объявленным в личном разделе
родительского пакета. Например, тело дочернего пакета может получить
доступ к компонентам записи, объявленной в личном разделе его
родительского пакета. Рассмотрим пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Privacy.Private_Type_Child

    package My_Types is

       type Priv_Rec is private;

    private

       type Priv_Rec is record
          Number : Integer := 42;
       end record;

    end My_Types;

    package My_Types.Ops is

       procedure Display (E : Priv_Rec);

    end My_Types.Ops;

    with Ada.Text_IO; use Ada.Text_IO;

    package body My_Types.Ops is

       procedure Display (E : Priv_Rec) is
       begin
          Put_Line ("Priv_Rec.Number: "
                    & Integer'Image (E.Number));
       end Display;

    end My_Types.Ops;

    with Ada.Text_IO;  use Ada.Text_IO;

    with My_Types;     use My_Types;
    with My_Types.Ops; use My_Types.Ops;

    procedure Main is
       E : Priv_Rec;
    begin
       Put_Line ("Presenting information:");

       --  Следующий вызов привёл бы здесь
       --  к ошибке компиляции:
       --
       --  Put_Line ("Priv_Rec.Number: "
       --            & Integer'Image (E.Number));

       Display (E);
    end Main;

В этом примере из процедуры :ada:`Main` нет доступа к компоненту
:ada:`Number` записи типа :ada:`Priv_Rec`. Обратите внимание на
закомментированный вызов :ada:`Put_Line` в :ada:`Main`. Попытка обратиться
здесь к компоненту :ada:`Number` приведёт к ошибке компиляции.
Но в теле пакета :ada:`My_Types.Ops` этот компонент доступен, поскольку
:ada:`Ops` является дочерним пакетом :ada:`My_Types`. Следовательно,
из тела :ada:`Ops` видно полное объявление типа :ada:`Priv_Rec`,
находящееся в личном разделе родительского пакета :ada:`My_Types`.
Поэтому тот же вызов :ada:`Put_Line`, который в процедуре :ada:`Main`
вызвал бы ошибку компиляции, в процедуре :ada:`Display` пакета
:ada:`My_Types.Ops` работает без проблем.

Эти правила изоляции позволяют расширять возможности родительского
пакета с помощью дочерних пакетов, сохраняя при этом инкапсуляцию.

Как мы уже упоминали, доступ к личному разделу спецификации
родительского пакета :ada:`P` есть и в личном разделе спецификации
дочернего пакета :ada:`P.C`. В следующем примере мы объявляем объект
личного типа :ada:`Priv_Rec` в личном разделе дочернего пакета
:ada:`My_Types.Child` *и* напрямую инициализируем компонент
:ada:`Number` записи :ada:`Priv_Rec`:

.. code-block:: ada

    package My_Types.Child is

    private

       E : Priv_Rec := (Number => 99);

    end My_Types.Ops;

Как и следовало ожидать, мы не сможем инициализировать этот
компонент, если перенесём объявление в видимый раздел того же
дочернего пакета:

.. code-block:: ada

    package My_Types.Child is

       E : Priv_Rec := (Number => 99);

    end My_Types.Ops;

Последнее объявление вызывает ошибку компиляции, поскольку
:ada:`Priv_Rec` |mdash| личный тип. Видимый раздел :ada:`My_Types.Child`
доступен за пределами дочернего пакета, поэтому в этой части
спецификации Ada запрещает доступ к сведениям из личного раздела.
В обоих примерах в конце пакета в оригинале допущена опечатка.
Вместо :ada:`end My_Types.Ops;` следует читать :ada:`end My_Types.Child;`
(прим. перев.).
