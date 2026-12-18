Подробнее о записях
===================

.. include:: ../../../global.txt

Типы записей с динамически определяемым размером
------------------------------------------------

Ранее мы видели
:ref:`несколько простых примеров типов записей <Intro_Ada_Record_Type_Declaration>`.
Теперь рассмотрим более сложные возможности этой важной конструкции
языка Ada.

Обратите внимание, что размер записи не обязательно должен быть
известен во время компиляции. Это иллюстрирует следующий пример:

.. ?? Без прагмы, задающей порядок предвыполнения, в этом примере
.. ?? возможны проблемы с порядком предвыполнения.
.. ?? Стоит упростить или перестроить пример, чтобы их избежать.

.. code:: ada no_button project=Courses.Intro_To_Ada.More_About_Records.Var_Size_Record
    :class: ada-syntax-only

    package Runtime_Length is
       function Compute_Max_Len return Natural;
    end Runtime_Length;

    with Runtime_Length; use Runtime_Length;

    package Var_Size_Record is
        Max_Len : constant Natural :=
                    Compute_Max_Len;
        --          ^ Неизвестно при компиляции

        type Items_Array is
          array (Positive range <>) of Integer;

        type Growable_Stack is record
           Items : Items_Array (1 .. Max_Len);
           Len   : Natural;
        end record;
        --  Growable_Stack - определённый тип, но
        --  его размер при компиляции неизвестен.

        G : Growable_Stack;
    end Var_Size_Record;

Определять размер записи во время выполнения вполне допустимо,
но учтите, что все объекты этого типа будут иметь одинаковый размер.

.. _Intro_Ada_Record_Discriminants:

Записи с дискриминантом
-----------------------

В приведённом выше примере размер поля :ada:`Items` определяется
один раз во время выполнения, поэтому все экземпляры
:ada:`Growable_Stack` будут одного размера. Но что, если нам нужны
объекты разного размера? Как мы уже видели, массивы дают такую
возможность. У разных объектов одного неограниченного типа массива
размеры могут различаться.

Добиться того же для записей позволяет особая разновидность поля,
называемая дискриминантом:

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Records.Var_Size_Record_2

    package Var_Size_Record_2 is
        type Items_Array is
          array (Positive range <>) of Integer;

        type Growable_Stack (Max_Len : Natural) is
        record
        --                   ^ Дискриминант. После
        --                     инициализации его
        --                     изменить нельзя.
           Items : Items_Array (1 .. Max_Len);
           Len   : Natural := 0;
        end record;
        --  Growable_Stack - неопределённый тип
        --  (как и массив без ограничений)
    end Var_Size_Record_2;

В простейшем случае дискриминанты постоянны. После инициализации
объекта изменить их значения нельзя. Это вполне естественно, если
учесть, что от них зависит размер объекта.

Кроме того, если при объявлении дискриминанта не задано значение
по умолчанию, тип считается неопределённым независимо от того,
используется ли дискриминант для задания размера объекта:

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Records.Test_Discriminants
    :class: ada-expect-compile-error

    package Test_Discriminants is
       type Point (X, Y : Natural) is record
          null;
       end record;

       P : Point;
       --  ОШИБКА: тип Point неопределён. Нужны
       --  значения дискриминантов или значения
       --  по умолчанию.

       P2 : Point (1, 2);
       P3 : Point := (1, 2);
       --  Эти два объявления равносильны.

    end Test_Discriminants;

Это также означает, что в приведённом выше примере нельзя объявить
массив значений типа :ada:`Point`, поскольку размер объекта
:ada:`Point` не задан.

Как отмечено в примере, дискриминантам можно задать значения
по умолчанию. Тогда при объявлении переменных типа :ada:`Point`
значения дискриминантов указывать необязательно. Вот как будет
выглядеть наш пример:

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Records.Test_Discriminants

    package Test_Discriminants is
       type Point (X, Y : Natural := 0) is record
          null;
       end record;

       P : Point;
       --  Теперь достаточно указать тип Point.
       --  В этом случае для X и Y используются
       --  значения по умолчанию, то есть нули
       --  для обоих дискриминантов.

       P2 : Point (1, 2);
       P3 : Point := (1, 2);
       --  Значения по-прежнему можно задать явно.

    end Test_Discriminants;

Обратите внимание, что, хотя для дискриминантов типа :ada:`Point`
теперь заданы значения по умолчанию, мы по-прежнему вправе указать
значения явно, как в объявлениях :ada:`P2` и :ada:`P3`.

В большинстве других отношений дискриминанты ведут себя как обычные
поля. Как показано выше, их значения нужно указывать в агрегатах,
а обращаться к ним можно с помощью точечной нотации.

.. code:: ada run_button project=Courses.Intro_To_Ada.More_About_Records.Var_Size_Record_2

    with Ada.Text_IO;       use Ada.Text_IO;

    with Var_Size_Record_2; use Var_Size_Record_2;

    procedure Main is
       procedure Print_Stack (G : Growable_Stack) is
       begin
          Put ("<Stack, items: [");
          for I in G.Items'Range loop
             exit when I > G.Len;
             Put (" " & Integer'Image (G.Items (I)));
          end loop;
          Put_Line ("]>");
       end Print_Stack;

       S : Growable_Stack :=
         (Max_Len => 128,
          Items   => (1, 2, 3, 4, others => <>),
          Len     => 4);
    begin
       Print_Stack (S);
    end Main;

.. note::
    В приведённых выше примерах мы использовали дискриминант для
    определения размера массива, но этим его применение не
    ограничивается. Например, от него может зависеть размер
    вложенной записи с дискриминантом.

.. _Intro_Ada_Variant_Records:

Записи с вариантами
-------------------

До сих пор мы использовали дискриминанты для объявления записей
разного размера. В таких записях от дискриминанта зависит размер
одного или нескольких компонентов.

Дискриминанты позволяют также создавать так называемые «записи
с вариантами». В зависимости от значения дискриминанта такие записи
содержат разные наборы полей.

.. code:: ada compile_button project=Courses.Intro_To_Ada.More_About_Records.Variant_Record

    package Variant_Record is
       --  Предварительное объявление типа Expr
       type Expr;

       --  Ссылка на объект типа Expr
       type Expr_Access is access Expr;

       type Expr_Kind_Type is (Bin_Op_Plus,
                               Bin_Op_Minus,
                               Num);
       --  Обычный перечислимый тип

       type Expr (Kind : Expr_Kind_Type) is record
          --      ^ Дискриминант - значение
          --        перечислимого типа
          case Kind is
             when Bin_Op_Plus | Bin_Op_Minus =>
                Left, Right : Expr_Access;
             when Num =>
                Val : Integer;
          end case;
          --  Раздел вариантов допускается только
          --  один и только в конце записи, но
          --  возможны вложенные разделы.
       end record;
    end Variant_Record;

Поля из ветви :ada:`when` доступны только тогда, когда значение
дискриминанта соответствует этой ветви. В приведённом выше примере
к полям :ada:`Left` и :ada:`Right` можно обращаться, только если
:ada:`Kind` равен :ada:`Bin_Op_Plus` или :ada:`Bin_Op_Minus`.

Если вы попытаетесь обратиться к полю, которого нет в данном
варианте записи, будет возбуждено исключение :ada:`Constraint_Error`.

.. code:: ada run_button project=Courses.Intro_To_Ada.More_About_Records.Variant_Record
    :class: ada-run-expect-failure

    with Variant_Record; use Variant_Record;

    procedure Main is
       E : Expr := (Num, 12);
    begin
       E.Left := new Expr'(Num, 15);
       --  Скомпилируется, но при запуске - ошибка
    end Main;

А вот как можно написать вычислитель выражений:

.. code:: ada run_button project=Courses.Intro_To_Ada.More_About_Records.Variant_Record

    with Ada.Text_IO;    use Ada.Text_IO;

    with Variant_Record; use Variant_Record;

    procedure Main is
       function Eval_Expr (E : Expr) return Integer is
         (case E.Kind is
          when Bin_Op_Plus  =>
                 Eval_Expr (E.Left.all)
                 + Eval_Expr (E.Right.all),
          when Bin_Op_Minus =>
                 Eval_Expr (E.Left.all)
                 - Eval_Expr (E.Right.all),
          when Num => E.Val);

       E : Expr := (Bin_Op_Plus,
                    new Expr'(Bin_Op_Minus,
                              new Expr'(Num, 12),
                              new Expr'(Num, 15)),
                    new Expr'(Num, 3));
    begin
       Put_Line (Integer'Image (Eval_Expr (E)));
    end Main;

.. admonition:: В других языках

    Записи с вариантами в Ada очень похожи на типы-суммы в таких
    функциональных языках, как OCaml и Haskell. Существенное отличие
    состоит в том, что в Ada дискриминант является отдельным полем,
    тогда как «метка» типа-суммы встроена в сам тип и доступна
    только при сопоставлении с образцом.

    Есть и другие различия. Например, в Ada у записи с вариантами
    бывает несколько дискриминантов. Тем не менее такие записи
    позволяют моделировать данные так же, как и типы-суммы
    в функциональных языках.

    По сравнению с объединениями в C и C++ записи с вариантами в Ada
    предоставляют больше возможностей, а благодаря проверкам во время
    выполнения они ещё и безопаснее.
