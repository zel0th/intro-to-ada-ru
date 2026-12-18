Задачность
==========

.. include:: ../../../global.txt

В Ada для параллельного выполнения программ служат задачи и защищённые
объекты. В следующих разделах мы рассмотрим их подробнее.

Задачи
------

Задачу можно рассматривать как приложение, которое выполняется *одновременно*
с основным приложением. В других языках программирования аналог задачи часто
называют :wikipedia:`потоком <Thread_(computing)>`, а задачность называют
:wikipedia:`многопоточностью <Thread_(computing)#Multithreading>`.

Задачи могут синхронизироваться с основным приложением или обрабатывать
информацию совершенно независимо от него. Посмотрим, как это устроено.

Простая задача
~~~~~~~~~~~~~~

Задачи объявляются с использованием ключевого слова :ada:`task`. Реализация
задачи определяется в теле задачи (:ada:`task body`). Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Simple_Task
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Task is
       task T;

       task body T is
       begin
          Put_Line ("In task T");
       end T;
    begin
       Put_Line ("In main");
    end Show_Simple_Task;

Здесь мы объявляем и реализуем задачу :ada:`T`. При запуске основного
приложения задача :ada:`T` запускается автоматически. Отдельно запускать её
не требуется. Запустив приложение, мы увидим, что выполняются оба вызова
:ada:`Put_Line`.

Обратим внимание на несколько деталей.

- Основное приложение само по себе является задачей. Её называют основной
  задачей или задачей окружения.

  - В этом примере основная задача приложения выполняет подпрограмму
    :ada:`Show_Simple_Task`.

- Задача :ada:`T` является подзадачей.

  - У каждой подзадачи есть *хозяин* (англ. *master*). Это программная
    конструкция, в которой объявлена подзадача. В данном случае хозяином
    :ada:`T` служит основная подпрограмма :ada:`Show_Simple_Task`.

  - Конструкцию-хозяина выполняет некоторая внешняя задача. Будем называть её
    задачей-родителем данной подзадачи.

- Число подзадач не ограничено одной. Например, добавим ещё одну задачу
  :ada:`T2`.

  - Она также запускается автоматически и выполняется *одновременно* с
    задачей :ada:`T` и основной задачей. Вот как выглядит программа:

    .. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Multiple_Simple_Task
        :class: ada-run-expect-variable-output

        with Ada.Text_IO; use Ada.Text_IO;

        procedure Show_Simple_Tasks is
           task T;
           task T2;

           task body T is
           begin
              Put_Line ("In task T");
           end T;

           task body T2 is
           begin
              Put_Line ("In task T2");
           end T2;

        begin
           Put_Line ("In main");
        end Show_Simple_Tasks;

Простая синхронизация
~~~~~~~~~~~~~~~~~~~~~

Как мы только что видели, когда выполнение конструкции-хозяина доходит до
:ada:`begin`, её подзадачи запускаются автоматически. Задача-родитель
продолжает выполнять операторы этой конструкции. Выполнив последний оператор,
она ждёт, пока закончат работу все подзадачи. Это ожидание и обеспечивает
синхронизацию задачи-родителя с подзадачами. Только после синхронизации
выполнение конструкции-хозяина завершается. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Simple_Sync

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Sync is
       task T;
       task body T is
       begin
          for I in 1 .. 10 loop
             Put_Line ("hello");
          end loop;
       end T;
    begin
       null;
       --  Здесь ждём завершения
       --  всех задач
    end Show_Simple_Sync;

По тому же правилу любая подпрограмма, в которой объявлены подзадачи, перед
возвратом ждёт их завершения. Это относится и к основной подпрограмме, и ко
всем подпрограммам, которые она вызывает прямо или косвенно.

Синхронизация также происходит, если мы вынесем задачу в отдельный пакет. В
приведенном ниже примере мы объявляем задачу :ada:`T` в пакете
:ada:`Simple_Sync_Pkg`.

.. code:: ada no_button project=Courses.Intro_To_Ada.Tasking.Simple_Sync_Pkg
    :class: ada-syntax-only

    package Simple_Sync_Pkg is
       task T;
    end Simple_Sync_Pkg;

Вот соответствующее тело пакета:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Tasking.Simple_Sync_Pkg

    with Ada.Text_IO; use Ada.Text_IO;

    package body Simple_Sync_Pkg is
       task body T is
       begin
          for I in 1 .. 10 loop
             Put_Line ("hello");
          end loop;
       end T;
    end Simple_Sync_Pkg;

Поскольку пакет указан в предложении :ada:`with` основной процедуры,
объявленная в пакете задача :ada:`T` становится подзадачей основной задачи.
Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Simple_Sync_Pkg

    with Simple_Sync_Pkg;

    procedure Test_Simple_Sync_Pkg is
    begin
       null;
       --  Здесь ждём завершения
       --  всех задач
    end Test_Simple_Sync_Pkg;

После возврата из основной подпрограммы основная задача перед завершением
синхронизируется со всеми подзадачами, созданными в пакетах. В нашем примере
это задача :ada:`T` из пакета :ada:`Simple_Sync_Pkg`.

Оператор задержки
~~~~~~~~~~~~~~~~~

Оператор задержки с ключевым словом :ada:`delay` приостанавливает текущую
задачу на указанное число секунд. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Delay
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Delay is

       task T;

       task body T is
       begin
          for I in 1 .. 5 loop
             Put_Line ("hello from task T");
             delay 1.0;
             --    ^ Ждём одну секунду
          end loop;
       end T;
    begin
       delay 1.5;
       Put_Line ("hello from main");
    end Show_Delay;

В этом примере задача :ada:`T` ждёт одну секунду после каждого вывода
приветствия. Основная задача ждёт 1,5 секунды, прежде чем вывести своё
приветствие.

Синхронизация: рандеву
~~~~~~~~~~~~~~~~~~~~~~

До сих пор синхронизация происходила автоматически в конце
конструкции-хозяина, в которой объявлена подзадача. С помощью ключевого слова
:ada:`entry` мы можем задать и собственные точки синхронизации. *Вход* задачи
напоминает особую подпрограмму, которую вызывает другая задача. Как мы вскоре
увидим, синтаксис вызова похож на вызов процедуры.

В теле задачи ключевое слово :ada:`accept` указывает, где именно задача
принимает вызов входа. Дойдя до оператора :ada:`accept`, задача ожидает
синхронизации с другой задачей. Рассмотрим действия обеих задач.

- Задача, в которой объявлен вход, ждёт на операторе принятия :ada:`accept`.
  Здесь она готова принять вызов этого входа, например от задачи-родителя.

- Другая задача вызывает этот вход так же, как вызвала бы процедуру, и тем
  самым синхронизируется с первой задачей.

Такая синхронизация между задачами называется *рандеву*. Рассмотрим пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Rendezvous
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Rendezvous is

       task T is
          entry Start;
       end T;

       task body T is
       begin
          accept Start;
          --     ^ Ждём, пока кто-нибудь
          --       вызовет вход

          Put_Line ("In T");
       end T;

    begin
       Put_Line ("In Main");

       --  Вызываем вход задачи T
       T.Start;
    end Show_Rendezvous;

В этом примере мы объявляем вход :ada:`Start` задачи :ada:`T`. В теле задачи
мы реализуем его с помощью оператора принятия :ada:`accept Start`. Дойдя до
этой точки, задача :ada:`T` ждёт, пока другая задача вызовет её вход. В нашем
примере это делает основная задача в операторе :ada:`T.Start`. После рандеву
основная задача и задача :ada:`T` снова выполняются параллельно. В последний
раз они синхронизируются при завершении основной подпрограммы
:ada:`Show_Rendezvous`.

Пока обе задачи синхронизированы, принимающая задача может выполнить
несколько операторов. Для этого служит блок :ada:`do ... end`. В предыдущем
примере мы могли бы написать :ada:`accept Start do <операторы>; end;`. Именно
такой блок мы используем в следующем примере.

Цикл с оператором select
~~~~~~~~~~~~~~~~~~~~~~~~

Задача может принимать вызовы одного и того же входа сколько угодно раз, даже
в бесконечном цикле. Однако такой цикл не даст подзадаче завершиться, и
задача-родитель, дойдя до конца своей работы, навсегда останется в ожидании.
Поэтому в теле задачи операторы :ada:`accept` в цикле часто сочетают с
оператором :ada:`select ... or terminate`. Упрощённо говоря, он позволяет
задаче-родителю автоматически завершить подзадачу, когда выполнение
конструкции-хозяина подходит к концу. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Rendezvous_Loop
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Rendezvous_Loop is

       task T is
          entry Reset;
          entry Increment;
       end T;

       task body T is
          Cnt : Integer := 0;
       begin
          loop
             select
                accept Reset do
                   Cnt := 0;
                end Reset;
                Put_Line ("Reset");
             or
                accept Increment do
                   Cnt := Cnt + 1;
                end Increment;
                Put_Line ("In T's loop ("
                          & Integer'Image (Cnt)
                          & ")");
             or
                terminate;
             end select;
          end loop;
       end T;

    begin
       Put_Line ("In Main");

       for I in 1 .. 4 loop
          --  Несколько раз вызываем вход задачи T
          T.Increment;
       end loop;

       T.Reset;
       for I in 1 .. 4 loop
          --  Несколько раз вызываем вход задачи T
          T.Increment;
       end loop;

    end Show_Rendezvous_Loop;

В этом примере тело задачи содержит бесконечный цикл, в котором задача
принимает вызовы входов :ada:`Reset` и :ada:`Increment`. Рассмотрим работу
программы подробнее.

- В блоке :ada:`accept Increment do ... end` значение счётчика увеличивается
  на единицу.

    - Пока задача :ada:`T` выполняет блок :ada:`do ... end`, основная задача
      ждёт завершения блока.

- Основная задача несколько раз вызывает вход :ada:`Increment` в цикле с
  диапазоном :ada:`1 .. 4`. Перед вторым циклом она вызывает вход
  :ada:`Reset`.

    - Благодаря бесконечному циклу задача :ada:`T` снова и снова готова
      принимать вызовы входов :ada:`Reset` и :ada:`Increment`.

    - Когда выполнение конструкции-хозяина (подпрограммы
      :ada:`Show_Rendezvous_Loop`) подходит к концу, проверяется состояние
      задачи :ada:`T`. Хотя она по-прежнему готова принимать вызовы
      :ada:`Reset` и :ada:`Increment`, ветвь :ada:`or terminate` оператора
      :ada:`select` позволяет ей завершиться вместе с подпрограммой.

Циклические задачи
~~~~~~~~~~~~~~~~~~

В предыдущем примере мы видели, как приостановить задачу на заданное время с
помощью ключевого слова :ada:`delay`. Однако оператор задержки в цикле сам по
себе не гарантирует равных интервалов между итерациями. Допустим, между двумя
выполнениями оператора задержки вызывается процедура, которая выполняет
трудоёмкие вычисления:

.. code-block:: ada

          while True loop
             delay 1.0;
             --    ^ Ждём одну секунду
             Computational_Intensive_App;
          end loop;

В этом случае после десяти выполнений оператора :ada:`delay` пройдёт больше
десяти секунд. Время работы процедуры :ada:`Computational_Intensive_App`
сдвигает начало каждой следующей итерации. Во многих случаях такой дрейф
несущественен, и достаточно обычного оператора :ada:`delay`.

Однако бывают ситуации, когда такой дрейф недопустим. Тогда используют
оператор :ada:`delay until`, который задаёт точный момент окончания задержки.
Это позволяет выдерживать постоянные интервалы, что особенно полезно в
приложениях реального времени.

Вскоре мы увидим, как возникает дрейф и как оператор :ada:`delay until`
позволяет его избежать. Сначала рассмотрим вспомогательный пакет. Процедура
:ada:`Show_Elapsed_Time` измеряет прошедшее время, а процедура
:ada:`Computational_Intensive_App` имитирует длительные вычисления с помощью
простой задержки. Вот полный текст пакета:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Tasking.Show_Time

    with Ada.Real_Time; use Ada.Real_Time;

    package Delay_Aux_Pkg is

       function Get_Start_Time return Time
         with Inline;

       procedure Show_Elapsed_Time
         with Inline;

       procedure Computational_Intensive_App;
    private
       Start_Time   : Time := Clock;

       function Get_Start_Time return Time is
         (Start_Time);

    end Delay_Aux_Pkg;

    with Ada.Text_IO; use Ada.Text_IO;

    package body Delay_Aux_Pkg is

       procedure Show_Elapsed_Time is
          Now_Time     : Time;
          Elapsed_Time : Time_Span;
       begin
          Now_Time     := Clock;
          Elapsed_Time := Now_Time - Start_Time;
          Put_Line ("Elapsed time "
                    & Duration'Image
                        (To_Duration (Elapsed_Time))
                    & " seconds");
       end Show_Elapsed_Time;

       procedure Computational_Intensive_App is
       begin
          delay 0.5;
       end Computational_Intensive_App;

    end Delay_Aux_Pkg;

Используя этот вспомогательный пакет, напишем приложение, в котором
проявляется дрейф:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Time
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;   use Ada.Text_IO;
    with Ada.Real_Time; use Ada.Real_Time;

    with Delay_Aux_Pkg;

    procedure Show_Time_Task is
       package Aux renames Delay_Aux_Pkg;

       task T;

       task body T is
          Cnt   : Integer := 1;
       begin
          for I in 1 .. 5 loop
             delay 1.0;

             Aux.Show_Elapsed_Time;
             Aux.Computational_Intensive_App;

             Put_Line ("Cycle # "
                       & Integer'Image (Cnt));
             Cnt  := Cnt + 1;
          end loop;
          Put_Line ("Finished time-drifting loop");
       end T;

    begin
       null;
    end Show_Time_Task;

Запустив приложение, мы увидим, что к третьему замеру прошло уже около
четырёх секунд. Дрейф возникает из-за вызовов
:ada:`Computational_Intensive_App`. Оператор :ada:`delay until` позволяет
избежать накопления задержки и выдерживать интервал в одну секунду:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Time
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;   use Ada.Text_IO;
    with Ada.Real_Time; use Ada.Real_Time;

    with Delay_Aux_Pkg;

    procedure Show_Time_Task is
       package Aux renames Delay_Aux_Pkg;

       task T;

       task body T is
          Cycle : constant Time_Span :=
            Milliseconds (1000);
          Next  : Time := Aux.Get_Start_Time
                          + Cycle;

          Cnt   : Integer := 1;
       begin
          for I in 1 .. 5 loop
             delay until Next;

             Aux.Show_Elapsed_Time;
             Aux.Computational_Intensive_App;

             --  Вычисляем время следующего
             --  запуска с шагом в одну секунду
             Next := Next + Cycle;

             Put_Line ("Cycle # "
                       & Integer'Image (Cnt));
             Cnt  := Cnt + 1;
          end loop;
          Put_Line ("Finished cycling");
       end T;

    begin
       null;
    end Show_Time_Task;

Теперь при запуске приложения видно, что благодаря оператору
:ada:`delay until` вызовы :ada:`Computational_Intensive_App` не нарушают
секундного интервала между итерациями.

Защищённые объекты
------------------

Когда несколько задач одновременно обращаются к общим данным, они рискуют их
повредить. Например, если одна задача перезаписывает часть данных в тот
момент, когда другая их читает, вторая задача может получить несогласованные
данные. Для согласованного доступа к общей информации служат *защищённые
объекты*.

Защищённые объекты инкапсулируют данные и предоставляют доступ к ним через
*защищённые операции*. Такими операциями служат подпрограммы или защищённые
входы. Защищённые объекты предохраняют данные от повреждения из-за состояния
гонки и других последствий одновременного доступа.

.. admonition:: Важно

    Защитить объекты от одновременного доступа можно и с помощью задач Ada. В
    Ada 83, первой версии языка, это был *единственный* способ такой защиты.
    Однако применять защищённые объекты гораздо проще, чем реализовывать
    аналогичные механизмы одними лишь задачами. Если цель состоит только в
    защите данных, лучше использовать защищённые объекты.

Простой объект
~~~~~~~~~~~~~~

Защищённый объект объявляют с помощью ключевого слова :ada:`protected`.
Синтаксис похож на синтаксис пакетов. В видимом разделе объявляют операции
(например, процедуры и функции), а в личном разделе хранят данные. Реализация
операций находится в теле защищённого объекта (:ada:`protected body`).
Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Protected_Objects

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Protected_Objects is

       protected Obj is
          --  Здесь операции (только подпрограммы)
          procedure Set (V : Integer);
          function Get return Integer;
       private
          --  Здесь данные
          Local : Integer := 0;
       end Obj;

       protected body Obj is
          --  Процедуры могут изменять данные
          procedure Set (V : Integer) is
          begin
             Local := V;
          end Set;

          --  Функции не могут изменять данные
          function Get return Integer is
          begin
             return Local;
          end Get;
       end Obj;

    begin
       Obj.Set (5);
       Put_Line ("Number is: "
                 & Integer'Image (Obj.Get));
    end Show_Protected_Objects;

В этом примере мы определяем две операции для объекта :ada:`Obj`, а именно
:ada:`Set` и :ada:`Get`. Они реализованы в теле :ada:`Obj`. Синтаксис тот же,
что и у обычных процедур и функций. Здесь всё просто. Одна подпрограмма
записывает значение в :ada:`Local`, а другая читает его. Для вызова операций
в основном приложении мы используем точечную нотацию, например
:ada:`Obj.Get`.

Входы
~~~~~

Помимо защищённых процедур и функций, можно определить защищённые входы с
помощью ключевого слова :ada:`entry`. Для каждого входа ключевое слово
:ada:`when` задаёт барьер. Это условие, которое должно выполняться, чтобы
началось исполнение тела входа. Когда условие истинно, говорят, что барьер
*снят*.

В предыдущем примере операции над защищённым объектом реализованы с помощью
процедуры и функции. При этом :ada:`Obj.Get` позволяет прочитать значение ещё
до того, как :ada:`Obj.Set` его запишет. Чтобы результат такого чтения был
определён, мы задали начальное значение 0. Если вместо функции реализовать
:ada:`Obj.Get` как *вход*, барьер не позволит ни одной задаче прочитать
данные до их записи.

В следующем примере мы задаём барьер для операции :ada:`Obj.Get`. К
защищённому объекту обращаются две параллельно выполняющиеся задачи, основная
задача и задача :ada:`T`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Protected_Objects_Entries
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Protected_Objects_Entries is

       protected Obj is
          procedure Set (V : Integer);
          entry Get (V : out Integer);
       private
          Local  : Integer;
          Is_Set : Boolean := False;
       end Obj;

       protected body Obj is
          procedure Set (V : Integer) is
          begin
             Local := V;
             Is_Set := True;
          end Set;

          entry Get (V : out Integer)
            when Is_Set is
             --  Вход закрыт, пока условие ложно.
             --  Барьер проверяется при вызове
             --  входов и при выходе из процедур
             --  и входов. Вызывающая задача
             --  приостанавливается, пока
             --  барьер не будет снят.
          begin
             V := Local;
             Is_Set := False;
          end Get;
       end Obj;

       N : Integer := 0;

       task T;

       task body T is
       begin
          Put_Line
            ("Task T will delay for 4 seconds...");
          delay 4.0;

          Put_Line
            ("Task T will set Obj...");
          Obj.Set (5);

          Put_Line
            ("Task T has just set Obj...");
       end T;
    begin
       Put_Line
         ("Main application will get Obj...");
       Obj.Get (N);

       Put_Line
         ("Main application has retrieved Obj...");
       Put_Line
         ("Number is: " & Integer'Image (N));

    end Show_Protected_Objects_Entries;

Запустив пример, мы увидим, что при вызове :ada:`Obj.Get` основная задача
ждёт, пока задача :ada:`T` не запишет значение в защищённый объект с помощью
:ada:`Obj.Set`. Поскольку задача :ada:`T` приостановлена на четыре секунды,
основная задача тоже ждёт четыре секунды. Затем задача :ada:`T` записывает
данные в объект и снимает барьер для :ada:`Obj.Get`. Основная задача получает
данные и продолжает работу.

Задачные и защищённые типы
--------------------------

В предыдущих примерах мы определяли отдельные задачи и защищённые объекты. Их
можно описать и с помощью типов. Это позволит нам, например, создать
несколько задач одного типа.

.. _Intro_Ada_Task_Types:

Задачные типы
~~~~~~~~~~~~~

Задачный тип представляет собой обобщение задачи. Его объявление похоже на
объявление отдельной задачи, только вместо :ada:`task` пишут
:ada:`task type`. Само по себе объявление типа не создаёт и не запускает
задачу. Для этого нужно объявить объект задачного типа. То же самое
происходит и с обычными переменными. Объект создаётся при объявлении
переменной, а не при определении типа.

Чтобы проиллюстрировать это, мы повторим наш первый пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Single_Task_Object
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Task is
       task T;

       task body T is
       begin
          Put_Line ("In task T");
       end T;
    begin
       Put_Line ("In main");
    end Show_Simple_Task;

Теперь заменим объявление задачи :ada:`task T` объявлением задачного типа
:ada:`task type TT`. После определения типа :ada:`TT` объявим задачу
:ada:`A_Task` этого типа:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Simple_Task_Type
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Task_Type is
       task type TT;

       task body TT is
       begin
          Put_Line ("In task type TT");
       end TT;

       A_Task : TT;
    begin
       Put_Line ("In main");
    end Show_Simple_Task_Type;

Расширим пример и создадим массив задач. Для него используется тот же
синтаксис, что и для массива обычных переменных,
:ada:`array (<>) of Task_Type`. Кроме того, определив вход :ada:`Start`, мы
сможем передавать информацию каждой задаче в отдельности. Вот обновлённый
пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Task_Type_Array
    :class: ada-run-expect-variable-output

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Task_Type_Array is
       task type TT is
          entry Start (N : Integer);
       end TT;

       task body TT is
          Task_N : Integer;
       begin
          accept Start (N : Integer) do
             Task_N := N;
          end Start;
          Put_Line ("In task T: "
                    & Integer'Image (Task_N));
       end TT;

       My_Tasks : array (1 .. 5) of TT;
    begin
       Put_Line ("In main");

       for I in My_Tasks'Range loop
          My_Tasks (I).Start (I);
       end loop;
    end Show_Task_Type_Array;

В этом примере мы объявляем пять задач в массиве :ada:`My_Tasks`. Вызывая
вход :ada:`Start` каждой задачи, мы передаём ей её индекс в массиве.
Синхронизировавшись с основной задачей, каждая подзадача вызывает
:ada:`Put_Line` независимо от остальных.

Защищённые типы
~~~~~~~~~~~~~~~

Защищённый тип представляет собой обобщение защищённого объекта. Объявление
аналогично объявлению защищённого объекта с заменой :ada:`protected` на
:ada:`protected type`. Как и в случае задачных типов, для создания объекта
защищённого типа требуется отдельное объявление. Синтаксис похож на
объявление переменной и позволяет создавать массивы и другие составные
объекты из защищённых объектов.

Перепишем предыдущий пример с использованием защищённого типа:

.. code:: ada run_button project=Courses.Intro_To_Ada.Tasking.Show_Protected_Object_Type

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Protected_Object_Type is

       protected type P_Obj_Type is
          procedure Set (V : Integer);
          function Get return Integer;
       private
          Local : Integer := 0;
       end P_Obj_Type;

       protected body P_Obj_Type is
          procedure Set (V : Integer) is
          begin
             Local := V;
          end Set;

          function Get return Integer is
          begin
             return Local;
          end Get;
       end P_Obj_Type;

       Obj : P_Obj_Type;
    begin
       Obj.Set (5);
       Put_Line ("Number is: "
                 & Integer'Image (Obj.Get));
    end Show_Protected_Object_Type;

В этом примере мы сначала определяем защищённый тип :ada:`P_Obj_Type`, а
затем объявляем :ada:`Obj` как объект этого типа. Обратите внимание, что
основное приложение не изменилось. Для доступа к защищённому объекту мы
по-прежнему используем :ada:`Obj.Set` и :ada:`Obj.Get`.
