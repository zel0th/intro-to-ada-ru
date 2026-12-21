Стандартная библиотека: Дата и время
====================================

.. include:: ../../../global.txt

Стандартная библиотека предлагает два подхода к обработке дат и времени.

-  *Календарный* подход применяют в большинстве задач, связанных с датами
   и временем.

-  Подход *реального времени* предназначен для приложений, требующих
   повышенной точности. Он позволяет считывать показания монотонных часов и
   работать с интервалами времени. Этот подход не предусматривает работы с
   календарными датами.

Эти два подхода представлены в следующих разделах.

.. _Intro_Ada_Dates_Times:

Обработка даты и времени
------------------------

Пакет :ada:`Ada.Calendar` поддерживает обработку дат и времени. Рассмотрим
простой пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Current_Time
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Calendar; use Ada.Calendar;

    with Ada.Calendar.Formatting;
    use  Ada.Calendar.Formatting;

    procedure Display_Current_Time is
       Now : Time := Clock;
    begin
       Put_Line ("Current time: " & Image (Now));
    end Display_Current_Time;

В этом примере программа выводит текущие дату и время, полученные при вызове
функции :ada:`Clock`. Чтобы представить дату и время в виде строки
(:ada:`String`), мы вызываем функцию :ada:`Image` из пакета
:ada:`Ada.Calendar.Formatting`. Отдельные компоненты можно получить с помощью
процедуры :ada:`Split`. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Current_Year

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Calendar; use Ada.Calendar;

    procedure Display_Current_Year is
       Now         : Time := Clock;

       Now_Year    : Year_Number;
       Now_Month   : Month_Number;
       Now_Day     : Day_Number;
       Now_Seconds : Day_Duration;
    begin
       Split (Now,
              Now_Year,
              Now_Month,
              Now_Day,
              Now_Seconds);

       Put_Line ("Current year  is: "
                 & Year_Number'Image (Now_Year));
       Put_Line ("Current month is: "
                 & Month_Number'Image (Now_Month));
       Put_Line ("Current day   is: "
                 & Day_Number'Image (Now_Day));
    end Display_Current_Year;

Здесь мы получаем все компоненты и выводим год, месяц и день по отдельности.

Задержка до заданного момента
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Выполнение программы можно приостановить до определённой даты и времени. Как
мы видели в главе о задачности, для этого служит оператор :ada:`delay until`.
Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Delay_Next_Specific_Time

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Calendar; use Ada.Calendar;

    with Ada.Calendar.Formatting;
    use  Ada.Calendar.Formatting;

    with Ada.Calendar.Time_Zones;
    use  Ada.Calendar.Time_Zones;

    procedure Display_Delay_Next_Specific_Time is
       TZ   : Time_Offset := UTC_Time_Offset;
       Next : Time        :=
         Ada.Calendar.Formatting.Time_Of
           (Year        => 2018,
            Month       => 5,
            Day         => 1,
            Hour        => 15,
            Minute      => 0,
            Second      => 0,
            Sub_Second  => 0.0,
            Leap_Second => False,
            Time_Zone   => TZ);

       --  Next = 2018-05-01 15:00:00.00
       --         (местное время)
    begin
       Put_Line ("Let's wait until...");
       Put_Line (Image (Next, True, TZ));

       delay until Next;

       Put_Line ("Enough waiting!");
    end Display_Delay_Next_Specific_Time;

В этом примере мы задаём дату и время, инициализируя :ada:`Next` с помощью
вызова :ada:`Time_Of`. Эта функция принимает отдельные компоненты даты и
времени (год, месяц и т. д.) и возвращает значение типа :ada:`Time`. Поскольку
указанная дата уже прошла, оператор :ada:`delay until` не даст заметного
эффекта. Если же указать дату в будущем, программа будет ждать наступления
заданного момента.

Время в примере задано по местному часовому поясу. Если часовой пояс не
указан, по умолчанию используется всемирное координированное время
(*Coordinated Universal Time*, сокращённо UTC). Мы получаем смещение местного
времени относительно UTC с помощью функции :ada:`UTC_Time_Offset` из пакета
:ada:`Ada.Calendar.Time_Zones`. Достаточно инициализировать этим смещением
переменную :ada:`TZ` и передать её при вызове :ada:`Time_Of`, чтобы функция
интерпретировала дату и время как местные.

Тот же результат можно получить, задав начальное значение :ada:`Next` с
помощью строки типа :ada:`String`. Для этого вызовем функцию :ada:`Value` из
пакета :ada:`Ada.Calendar.Formatting`. Вот изменённый код:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Delay_Next_Specific_Time

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Calendar; use Ada.Calendar;

    with Ada.Calendar.Formatting;
    use  Ada.Calendar.Formatting;

    with Ada.Calendar.Time_Zones;
    use  Ada.Calendar.Time_Zones;

    procedure Display_Delay_Next_Specific_Time is
       TZ   : Time_Offset := UTC_Time_Offset;
       Next : Time        :=
         Ada.Calendar.Formatting.Value
           ("2018-05-01 15:00:00.00", TZ);

       --  Next = 2018-05-01 15:00:00.00
       --         (местное время)
    begin
       Put_Line ("Let's wait until...");
       Put_Line (Image (Next, True, TZ));

       delay until Next;

       Put_Line ("Enough waiting!");
    end Display_Delay_Next_Specific_Time;

Здесь мы снова передаём :ada:`TZ` при вызове :ada:`Value`, чтобы учесть
местный часовой пояс при разборе строки.

В приведённых выше примерах мы приостанавливали выполнение программы до
заданной даты и времени. Как мы видели в главе о задачности, задержку можно
задать и относительно текущего момента. Например, задержим выполнение
программы на пять секунд:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Delay_Next

    with Ada.Calendar; use Ada.Calendar;
    with Ada.Text_IO;  use Ada.Text_IO;

    procedure Display_Delay_Next is
       D    : Duration := 5.0;
       --                 ^ секунды
       Now  : Time     := Clock;
       Next : Time     := Now + D;
       --                       ^ прибавляем
       --                         интервал до
       --                         момента Next
    begin
       Put_Line ("Let's wait "
                 & Duration'Image (D)
                 & " seconds...");
       delay until Next;
       Put_Line ("Enough waiting!");
    end Display_Delay_Next;

В переменной :ada:`D` задан интервал в пять секунд. Прибавляем его к текущему
времени из :ada:`Now` и сохраняем сумму в :ada:`Next`. Полученное значение
используем в операторе :ada:`delay until`.

Режим реального времени
-----------------------

Помимо :ada:`Ada.Calendar`, стандартная библиотека содержит пакет
:ada:`Ada.Real_Time` для работы со временем в приложениях реального времени. В
нём тоже определён тип :ada:`Time`. В пакете :ada:`Ada.Calendar` этот тип
представляет дату и время по календарю. В пакете :ada:`Ada.Real_Time` он задаёт
момент на шкале монотонных часов и позволяет вычислять интервалы времени.

В предыдущем разделе мы использовали тип :ada:`Time` из пакета
:ada:`Ada.Calendar` и оператор :ada:`delay until`, чтобы приостановить
выполнение программы на пять секунд. Изменим этот пример, воспользовавшись
пакетом :ada:`Ada.Real_Time`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Delay_Next_Real_Time

    with Ada.Text_IO;   use Ada.Text_IO;
    with Ada.Real_Time; use Ada.Real_Time;

    procedure Display_Delay_Next_Real_Time is
       D     : Time_Span := Seconds (5);
       Next  : Time      := Clock + D;
    begin
       Put_Line ("Let's wait "
                 & Duration'Image (To_Duration (D))
                 & " seconds...");
       delay until Next;
       Put_Line ("Enough waiting!");
    end Display_Delay_Next_Real_Time;

Основное отличие состоит в том, что :ada:`D` теперь имеет тип
:ada:`Time_Span`, определённый в пакете :ada:`Ada.Real_Time`. Для
инициализации :ada:`D` мы вызываем функцию :ada:`Seconds`. Если нужно задать
интервал с большей точностью, можно вызвать :ada:`Nanoseconds`. Кроме того,
перед выводом значения :ada:`D` его нужно преобразовать к типу :ada:`Duration`
с помощью функции :ada:`To_Duration`.

Анализ производительности
~~~~~~~~~~~~~~~~~~~~~~~~~

Одно из интересных применений пакета :ada:`Ada.Real_Time` — анализ
производительности. Мы уже использовали этот пакет, когда обсуждали
задачность. Рассмотрим пример измерения времени выполнения:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Benchmarking
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;   use Ada.Text_IO;
    with Ada.Real_Time; use Ada.Real_Time;

    procedure Display_Benchmarking is

       procedure Computational_Intensive_App is
       begin
          delay 5.0;
       end Computational_Intensive_App;

       Start_Time, Stop_Time : Time;
       Elapsed_Time          : Time_Span;

    begin
       Start_Time := Clock;

       Computational_Intensive_App;

       Stop_Time    := Clock;
       Elapsed_Time := Stop_Time - Start_Time;

       Put_Line ("Elapsed time: "
                 & Duration'Image
                     (To_Duration (Elapsed_Time))
                 & " seconds");
    end Display_Benchmarking;

В этом примере процедура :ada:`Computational_Intensive_App` служит заглушкой
с единственным оператором задержки :ada:`delay`. Записываем показания часов до
и после вызова процедуры в :ada:`Start_Time` и :ada:`Stop_Time` и вычисляем
разность. При запуске программы получим ожидаемый результат — примерно пять
секунд, как и задано оператором :ada:`delay`.

Аналогичным образом можно измерить затраченное процессорное время. Для этого
служит пакет :ada:`Ada.Execution_Time`. Изменим предыдущий пример, чтобы
измерить процессорное время:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Benchmarking_CPU_Time
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;        use Ada.Text_IO;
    with Ada.Real_Time;      use Ada.Real_Time;
    with Ada.Execution_Time; use Ada.Execution_Time;

    procedure Display_Benchmarking_CPU_Time is

       procedure Computational_Intensive_App is
       begin
          delay 5.0;
       end Computational_Intensive_App;

       Start_Time, Stop_Time : CPU_Time;
       Elapsed_Time          : Time_Span;

    begin
       Start_Time := Clock;

       Computational_Intensive_App;

       Stop_Time    := Clock;
       Elapsed_Time := Stop_Time - Start_Time;

       Put_Line ("CPU time: "
                 & Duration'Image
                     (To_Duration (Elapsed_Time))
                 & " seconds");
    end Display_Benchmarking_CPU_Time;

В этом примере переменные :ada:`Start_Time` и :ada:`Stop_Time` имеют тип
:ada:`CPU_Time` вместо :ada:`Time`. Мы по-прежнему вызываем функцию
:ada:`Clock`, чтобы получить оба значения, и вычисляем их разность. Запустив
программу, мы увидим, что затраченное процессорное время значительно меньше
прежних пяти секунд. Дело в том, что оператор :ada:`delay` почти не расходует
процессорное время. Результат будет другим, если в процедуре
:ada:`Computational_Intensive_App` многократно вычислять в цикле
математическую функцию. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Dates_Times.Display_Benchmarking_Math
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;        use Ada.Text_IO;
    with Ada.Real_Time;      use Ada.Real_Time;
    with Ada.Execution_Time; use Ada.Execution_Time;

    with Ada.Numerics.Generic_Elementary_Functions;

    procedure Display_Benchmarking_Math is

       procedure Computational_Intensive_App is
          package Funcs is new
            Ada.Numerics.Generic_Elementary_Functions
              (Float_Type => Long_Long_Float);
          use Funcs;

          X : Long_Long_Float;
       begin
          for I in 0 .. 1_000_000 loop
             X := Tan (Arctan
                    (Tan (Arctan
                      (Tan (Arctan
                        (Tan (Arctan
                          (Tan (Arctan
                            (Tan (Arctan
                              (0.577))))))))))));
          end loop;
       end Computational_Intensive_App;

       procedure Benchm_Elapsed_Time is
          Start_Time, Stop_Time : Time;
          Elapsed_Time          : Time_Span;

       begin
          Start_Time := Clock;

          Computational_Intensive_App;

          Stop_Time    := Clock;
          Elapsed_Time := Stop_Time - Start_Time;

          Put_Line ("Elapsed time: "
                    & Duration'Image
                        (To_Duration (Elapsed_Time))
                    & " seconds");
       end Benchm_Elapsed_Time;

       procedure Benchm_CPU_Time is
          Start_Time, Stop_Time : CPU_Time;
          Elapsed_Time          : Time_Span;

       begin
          Start_Time := Clock;

          Computational_Intensive_App;

          Stop_Time    := Clock;
          Elapsed_Time := Stop_Time - Start_Time;

          Put_Line ("CPU time: "
                    & Duration'Image
                        (To_Duration (Elapsed_Time))
                    & " seconds");
       end Benchm_CPU_Time;
    begin
       Benchm_Elapsed_Time;
       Benchm_CPU_Time;
    end Display_Benchmarking_Math;

Теперь процедура :ada:`Computational_Intensive_App` выполняет математические
операции, требующие значительного процессорного времени. Поэтому полное время
выполнения и затраченное процессорное время гораздо ближе друг к другу, чем
раньше.
