Подпрограммы
============

.. _Intro_Ada_Subprograms:

.. include:: ../../../global.txt

Подпрограммы
------------

.. raw:: latex

    \setlength{\parskip}{4.7pt plus 1pt minus .5pt}

До сих пор мы использовали процедуры в основном для размещения исполняемого
кода главной программы. Процедура |mdash| один из видов *подпрограмм*.

В Ada есть два вида подпрограмм |mdash| *функции* и *процедуры*. Различие между
ними заключается в том, что функция возвращает значение, а процедура |mdash|
нет.

В этом примере показано объявление и определение функции:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Subprograms.Increment

    function Increment (I : Integer) return Integer;
    --  Объявляем функцию с одним параметром,
    --  которая возвращает целое число

    function Increment (I : Integer) return Integer is
       --  Определяем функцию Increment
    begin
        return I + 1;
    end Increment;

У подпрограмм в Ada, конечно же, бывают параметры. Обратите внимание на важную
синтаксическую деталь. Если у подпрограммы нет параметров, то и раздел
параметров в её объявлении полностью отсутствует.

.. code-block:: ada

   procedure Proc;

   function Func return Integer;

Вот еще один вариант предыдущего примера:

.. code:: ada no_button project=Courses.Intro_To_Ada.Subprograms.Increment_By
    :class: ada-syntax-only

    function Increment_By
      (I    : Integer := 0;
       Incr : Integer := 1) return Integer;
    --                ^ Значение по умолчанию

В этом примере мы видим, что параметры могут иметь значения по умолчанию. При
вызове подпрограммы такие параметры разрешается опускать. В отличие от C и C++,
в Ada при вызове подпрограммы без параметров круглые скобки не ставят.

Вот реализация функции, описанной выше:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Subprograms.Increment_By

    function Increment_By
      (I    : Integer := 0;
       Incr : Integer := 1) return Integer is
    begin
       return I + Incr;
    end Increment_By;

.. admonition:: В инструментарии GNAT

   Стандарт языка Ada не регламентирует, в каких файлах следует хранить
   спецификацию и тело подпрограммы. Он не предписывает ни определённой
   структуры файлов, ни конкретных расширений имён. Например, спецификацию и
   тело приведённой выше функции :ada:`Increment` мы могли бы сохранить в одном
   файле с именем :file:`increment.txt`. С точки зрения стандарта вполне
   допустимо даже поместить весь исходный код системы в один файл.

   В инструментарии GNAT, однако, действуют следующие правила именования
   файлов.

   - В файлах с расширением ``.ads`` хранятся спецификации.

   - В файлах с расширением ``.adb`` хранятся реализации.

   Таким образом, в GNAT спецификация функции :ada:`Increment` должна
   находиться в файле :file:`increment.ads`, а её реализация |mdash| в файле
   :file:`increment.adb`. Это правило распространяется и на пакеты, которые мы
   обсудим :doc:`позже <./modular_programming>`. Впрочем, это правило при
   необходимости удаётся обойти. Подробности см. в курсе
   `«Введение в инструментарий GNAT» <https://learn.adacore.com/courses/GNAT_Toolchain_Intro/index.html>`_
   или в
   `руководстве пользователя GPRbuild <https://docs.adacore.com/gprbuild-docs/html/gprbuild_ug.html>`_.


Вызовы подпрограмм
~~~~~~~~~~~~~~~~~~

Теперь вызовем нашу подпрограмму.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.Increment_By

    with Ada.Text_IO; use Ada.Text_IO;
    with Increment_By;

    procedure Show_Increment is
       A, B, C : Integer;
    begin
       C := Increment_By;
       --              ^ Вызов без параметров,
       --                значение I равно 0,
       --                а Incr равно 1

       Put_Line ("Using defaults for Increment_By is "
                 & Integer'Image (C));

       A := 10;
       B := 3;
       C := Increment_By (A, B);
       --                 ^ Позиционная передача

       Put_Line ("Increment of "
                 & Integer'Image (A)
                 & " with "
                 & Integer'Image (B)
                 & " is "
                 & Integer'Image (C));

       A := 20;
       B := 5;
       C := Increment_By (I    => A,
                          Incr => B);
        --                ^ Именованная передача

       Put_Line ("Increment of "
                 & Integer'Image (A)
                 & " with "
                 & Integer'Image (B)
                 & " is "
                 & Integer'Image (C));
    end Show_Increment;

При вызове подпрограммы в Ada разрешается указывать имена параметров независимо
от того, есть ли у них значения по умолчанию. При этом действуют следующие
правила.

- Позиционные параметры должны идти первыми.

- Позиционный параметр не может следовать за именованным параметром.

.. ?? I don't understand the following sentence.  If the param has a
.. ?? default value then you can omit the parameter, it has nothing
.. ?? to do with the use of positional versus named

По соглашению при вызове функции обычно указывают имена тех параметров, для
которых заданы значения по умолчанию. Вполне допустимо указывать и имена всех
параметров, если это делает код понятнее.

Вложенные подпрограммы
~~~~~~~~~~~~~~~~~~~~~~

Как уже упоминалось, Ada позволяет объявлять одну подпрограмму внутри другой.

Это полезно по двум причинам:

- Программа становится понятнее. Если вспомогательная подпрограмма нужна только
  одной другой подпрограмме, то по принципу локализации её стоит объявить
  внутри этой подпрограммы.

- Вложенные подпрограммы упрощают совместный доступ к данным, сохраняя контроль
  над ним. Им доступны параметры и все локальные переменные, объявленные во
  внешней области видимости.

В предыдущем примере мы можем избежать дублирования, вынеся вызов
:ada:`Put_Line` в отдельную процедуру. Вот сокращённый вариант с вложенной
процедурой :ada:`Display_Result`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.Increment_By

    with Ada.Text_IO; use Ada.Text_IO;
    with Increment_By;

    procedure Show_Increment is
       A, B, C : Integer;

       procedure Display_Result is
       begin
          Put_Line ("Increment of "
                    & Integer'Image (A)
                    & " with "
                    & Integer'Image (B)
                    & " is "
                    & Integer'Image (C));
       end Display_Result;

    begin
       A := 10;
       B := 3;
       C := Increment_By (A, B);
       Display_Result;
       A := 20;
       B := 5;
       C := Increment_By (A, B);
       Display_Result;
    end Show_Increment;

Вызов функций
~~~~~~~~~~~~~

Важная особенность вызова функции в Ada заключается в том, что возвращаемое
значение нельзя игнорировать. Поэтому вызов функции сам по себе не может
служить оператором.

Даже если результат функции вам не нужен, всё равно придётся явно сохранить его
в локальной переменной.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Subprograms.Quadruple
    :class: ada-expect-compile-error

    function Quadruple (I : Integer)
                        return Integer;

    function Quadruple (I : Integer)
                        return Integer is

        function Double (I : Integer)
                         return Integer is
        begin
           return I * 2;
        end Double;

       Res : Integer;
    begin
       Double (Double (I));
       --  ОШИБКА. Вызов функции Double
       --         недопустим как оператор

       Res := Double (Double (I));
       --  Верно. Результат Double
       --      присвоен переменной Res

       return Res;
    end Quadruple;

Запись :ada:`Double (Double (I));` ошибочна, поскольку мы не присваиваем
возвращаемое значение переменной. Правильная запись |mdash|
:ada:`Res := Double (Double (I));`.

.. admonition:: В инструментарии GNAT

    Если в GNAT включены все предупреждения, игнорировать результат функции ещё
    сложнее. Компилятор сообщает о неиспользуемых переменных. Например,
    следующий код вызовет предупреждение.

    .. code-block:: ada

        function Read_Int
           (Stream :     Network_Stream;
            Result : out Integer) return Boolean;

        procedure Main is
            Stream : Network_Stream := Get_Stream;
            My_Int : Integer;

            -- Предупреждение. Значение B
            --          нигде не читается.
            B : Boolean := Read_Int (Stream, My_Int);
        begin
           null;
        end Main;

    Есть два способа избавиться от этого предупреждения.

    - Пометить переменную с помощью :ada:`pragma Unreferenced`, как показано
      ниже.

    .. code-block:: ada

        B : Boolean := Read_Int (Stream, My_Int);
        pragma Unreferenced (B);

    - Дать переменной имя, содержащее одну из подстрок :ada:`discard`,
      :ada:`dummy`, :ada:`ignore`, :ada:`junk` или :ada:`unused` (без учёта
      регистра).

.. ?? This example might be confusing since out parameters have not been covered.
.. ?? It would be better to show an example where the function's side effect is on
.. ?? a non-local variable.  Maybe for the next version of the course.


.. _Intro_Ada_Parameter_Modes:

Виды параметров
---------------

.. amiard TODO: Talk about early returns from procedures, and grouping
   parameters.

Мы уже видели, что в Ada большое внимание уделяется безопасности программ.
Среди многочисленных способов её обеспечения выделим два.

- Ada требует, чтобы программист как можно точнее описал ожидаемое поведение
  программы. Тогда при обнаружении несоответствия компилятор сможет выдать
  предупреждение или отклонить программу.

- Ada предоставляет средства, которые по универсальности и гибкости сравнимы с
  указателями и динамическим управлением памятью. При этом они помогают
  избежать таких проблем, как утечки памяти и висячие ссылки.

Один из механизмов, помогающих решить обе задачи, |mdash| виды параметров. Для
каждого параметра подпрограммы задаётся один из следующих видов.

+---------------+--------------------------------------------+
| :ada:`in`     | Параметр доступен только для чтения        |
+---------------+--------------------------------------------+
| :ada:`out`    | Сначала запись, затем чтение               |
+---------------+--------------------------------------------+
| :ada:`in out` | Параметр доступен для чтения и записи      |
+---------------+--------------------------------------------+

По умолчанию параметр имеет вид :ada:`in`. Именно такие параметры мы
использовали в большинстве предыдущих примеров.

.. admonition:: Из истории языка

    Первоначально различие между функциями и процедурами было более
    существенным. До Ada 2012 у функций допускались только входные параметры
    (:ada:`in`).

Передача параметров при вызове
------------------------------

Параметры in
~~~~~~~~~~~~

Начнём с вида параметров, которым мы до сих пор пользовались неявно. Изменять
такие параметры нельзя, поэтому следующая программа вызовет ошибку при
компиляции.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.Swap
    :class: ada-expect-compile-error

    procedure Swap (A, B : Integer) is
       Tmp : Integer;
    begin
       Tmp := A;

       --  Ошибка. Присваивать значение
       --         параметру in нельзя
       A := B;

       --  Ошибка. Присваивать значение
       --         параметру in нельзя
       B := Tmp;
    end Swap;

Важно, что по умолчанию выбран именно вид :ada:`in`. Изменение параметра
допускается, только если программист явно укажет вид, разрешающий изменение.

Параметры in out
~~~~~~~~~~~~~~~~

Чтобы исправить приведённый выше код, укажем для параметров вид :ada:`in out`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.In_Out_Params

    with Ada.Text_IO; use Ada.Text_IO;

    procedure In_Out_Params is
       procedure Swap (A, B : in out Integer) is
          Tmp : Integer;
       begin
          Tmp := A;
          A   := B;
          B   := Tmp;
       end Swap;

       A : Integer := 12;
       B : Integer := 44;
    begin
        Swap (A, B);

        --  Выводит 44
        Put_Line (Integer'Image (A));
    end In_Out_Params;

Параметр :ada:`in out` обеспечивает доступ к переданному объекту как для
чтения, так и для записи. В приведённом примере после вызова процедуры
:ada:`Swap` значение переменной :ada:`A` изменяется.

.. attention::

    Параметры :ada:`in out` отчасти напоминают ссылки в C++ или параметры Java,
    через которые передаются ссылки на объекты. Однако стандарт Ada требует
    передавать параметры :ada:`in out` по ссылке лишь для отдельных категорий
    типов, о которых мы расскажем позже.

    Вид параметра |mdash| понятие более высокого уровня, чем способ передачи по
    значению или по ссылке. Например, компилятор вправе передать массив вида
    :ada:`in` по ссылке, если это эффективнее. Для программиста от этого ничего
    не меняется, поскольку присваивать значение такому параметру нельзя.
    Параметр дискретного типа всегда передаётся путём копирования независимо от
    его вида. На большинстве архитектур так эффективнее.

Параметры out
~~~~~~~~~~~~~

Вид :ada:`out` применяется, когда подпрограмма должна записать значение в
параметр, который к моменту вызова мог ещё не получить начального значения.
Читать выходной параметр разрешено, но делать это следует лишь после того, как
подпрограмма присвоила ему значение. Параметры :ada:`out` отчасти похожи на
возвращаемые значения функций. При нормальном возврате из подпрограммы
фактический параметр (переменная) получит то значение, которое выходной
параметр имел к моменту возврата.

.. admonition:: В других языках

    В Ada нет конструкции кортежа. Чтобы вернуть несколько значений как единый
    результат, пришлось бы объявить полноценный тип записи. Ещё один способ
    вернуть несколько значений из подпрограммы |mdash| использовать параметры
    :ada:`out`.

Например, процедура считывания целых чисел из сети может иметь одну из
следующих спецификаций:

.. code-block:: ada

    procedure Read_Int
       (Stream  :     Network_Stream;
        Success : out Boolean;
        Result  : out Integer);

    function Read_Int
       (Stream :     Network_Stream;
        Result : out Integer) return Boolean;

В идеале чтение параметра :ada:`out` до записи в него должно было бы вызывать
ошибку. Однако для этого потребовались бы либо дорогостоящие проверки во время
выполнения, либо сложные правила проверки при компиляции. Поэтому программисту
следует считать, что при вызове подпрограммы параметр :ada:`out` ведёт себя как
неинициализированная переменная.

.. admonition:: В инструментарии GNAT

    GNAT обнаруживает простые случаи неправильного использования параметров
    :ada:`out`. Например, для следующей программы компилятор выдаст
    предупреждение.

    .. code:: ada compile_button project=Courses.Intro_To_Ada.Subprograms.Out_Params

        procedure Outp is
           procedure Foo (A : out Integer) is
              B : Integer := A;
              --             ^ Предупреждение
              --               A не задана
           begin
              A := B;
           end Foo;
        begin
           null;
        end Outp;

Предварительное объявление подпрограмм
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Как мы уже видели, подпрограмму можно объявить, отложив её определение. Это
особенно полезно, когда две подпрограммы вызывают друг друга рекурсивно, как в
следующем примере.

.. ?? This example is rather contrived but I suspect that any realistic
.. ?? example would be in the context of recursive data structures and
.. ?? mutually dependent types, which have not been covered yet.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.Mutually_Recursive_Subprograms

    procedure Mutually_Recursive_Subprograms is
        procedure Compute_A (V : Natural);
        --  Предварительное объявление Compute_A

        procedure Compute_B (V : Natural) is
        begin
           if V > 5 then
              Compute_A (V - 1);
              --  Вызов Compute_A
           end if;
        end Compute_B;

        procedure Compute_A (V : Natural) is
        begin
           if V > 2 then
              Compute_B (V - 1);
              --  Вызов Compute_B
           end if;
        end Compute_A;
    begin
       Compute_A (15);
    end Mutually_Recursive_Subprograms;

.. _Intro_Ada_Subprogram_Renaming:

Переименование
--------------

Чтобы переименовать подпрограмму, объявляют для неё новое имя с помощью
ключевого слова :ada:`renames`.

.. code-block:: ada

    procedure New_Proc renames Original_Proc;

Переименование помогает сделать программу понятнее, например при использовании
стороннего кода, который вам нельзя изменять. Рассмотрим пример.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Subprograms.Proc_Renaming
   :class: nosyntax-check

    procedure A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed
      (A_Message : String);

    with Ada.Text_IO; use Ada.Text_IO;

    procedure A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed
      (A_Message : String) is
    begin
       Put_Line (A_Message);
    end A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed;

Как следует из имени процедуры, изменить его мы не вправе. Однако в нашем
тестовом приложении мы можем дать процедуре более короткое имя, например
:ada:`Show`, и пользоваться им. При переименовании нужно указать все параметры
исходной подпрограммы. При этом им тоже разрешается дать другие имена.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.Proc_Renaming
   :class: nosyntax-check

    with A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed;

    procedure Show_Renaming is

       procedure Show (S : String) renames
         A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed;

    begin
       Show ("Hello World!");
    end Show_Renaming;

Именем :ada:`A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed`
по-прежнему можно пользоваться и после объявления :ada:`Show`.

Переименовывать разрешается и подпрограммы стандартной библиотеки. Например,
дадим функции :ada:`Integer'Image` имя :ada:`Img`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Subprograms.Integer_Image_Renaming

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Image_Renaming is

       function Img (I : Integer) return String
         renames Integer'Image;

    begin
       Put_Line (Img (2));
       Put_Line (Img (3));
    end Show_Image_Renaming;

Переименование также позволяет задать выражения по умолчанию, которых не было в
исходном объявлении. Например, укажем :ada:`"Hello World!"` в качестве значения
по умолчанию для параметра типа :ada:`String` процедуры :ada:`Show`.

.. code-block:: ada

    with A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed;

    procedure Show_Renaming_Defaults is

       procedure Show (S : String := "Hello World!")
         renames
           A_Procedure_With_Very_Long_Name_That_Cannot_Be_Changed;

    begin
       Show;
    end Show_Renaming_Defaults;

.. raw:: latex

    \setlength{\parskip}{6pt plus 2pt}
