Исключения
==========

.. include:: ../../../global.txt

В Ada для обработки ошибок используются исключения. В отличие от многих
других языков, в Ada принято говорить о *возбуждении* исключений
(вместо *выбрасывания*) и об их *обработке* (вместо *перехвата*).

Объявление исключения
---------------------

В Ada исключения являются объектами, а не типами. Если вы привыкли
к тому, как работают исключения в Java или Python, это покажется вам
необычным. Вот как объявляется исключение:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Exceptions.Show_Exception

    package Exceptions is
        My_Except : exception;
        --  Объект, а не тип!
    end Exceptions;

Каждый такой объект обозначает целый «класс» или «семейство»
исключений. В Ada при объявлении подпрограммы не требуется перечислять
все исключения, которые она способна возбудить.

Возбуждение исключения
----------------------

Чтобы возбудить только что объявленное исключение, сделайте следующее:

.. code:: ada run_button project=Courses.Intro_To_Ada.Exceptions.Show_Exception
    :class: ada-run-expect-failure

    with Exceptions; use Exceptions;

    procedure Main is
    begin
       raise My_Except;
       --  Выполнение текущей последовательности
       --  операторов прерывается. Исключение
       --  My_Except распространяется до тех пор,
       --  пока не найдётся обработчик.
    end Main;

Здесь возбуждается исключение :ada:`My_Except`. При этом можно
также указать сообщение:

.. code:: ada run_button project=Courses.Intro_To_Ada.Exceptions.Show_Exception
    :class: ada-run-expect-failure

    with Exceptions; use Exceptions;

    procedure Main is
    begin
       raise My_Except with "My exception message";
       --  Выполнение текущей последовательности
       --  операторов прерывается. Исключение
       --  My_Except с сообщением передаётся
       --  до ближайшего подходящего обработчика.
    end Main;

В этом случае вместе с информацией об исключении мы увидим и это сообщение.

.. _Intro_Ada_Handling_An_Exception:

Обработка исключения
--------------------

Теперь рассмотрим, как обрабатывать исключения, которые возбуждает
наш код или вызываемые им библиотеки. В Ada удобно то, что обработчик
исключений можно добавить в любой блок операторов:

.. code:: ada run_button project=Courses.Intro_To_Ada.Exceptions.Show_Exception_Handling
    :class: ada-run-expect-failure

    with Ada.Text_IO; use Ada.Text_IO;
    with Ada.Exceptions;  use Ada.Exceptions;

    procedure Open_File is
       File : File_Type;
    begin
       --  Блок (последовательность операторов)
       begin
          Open (File, In_File, "input.txt");
       exception
          when E : Name_Error =>
          --       ^ Обрабатываемое исключение
             Put ("Cannot open input file : ");
             Put_Line (Exception_Message (E));
             raise;
             --  Повторно возбуждаем исключение
       end;
    end Open_File;

В приведённом выше примере мы используем функцию :ada:`Exception_Message`
из пакета :ada:`Ada.Exceptions`. Эта функция возвращает сообщение,
связанное с исключением, в виде строки.

Специально создавать блок для обработки исключений необязательно.
Достаточно добавить обработчик в блок операторов текущей подпрограммы:

.. code:: ada run_button project=Courses.Intro_To_Ada.Exceptions.Show_Exception_Message

    with Ada.Text_IO; use Ada.Text_IO;
    with Ada.Exceptions;  use Ada.Exceptions;

    procedure Open_File is
       File : File_Type;
    begin
       Open (File, In_File, "input.txt");
    --  Обработчик допустим в любом блоке
    exception
       when Name_Error =>
          Put ("Cannot open input file");
    end Open_File;

.. admonition:: Обратите внимание

    У обработчиков исключений есть важное ограничение. Исключения,
    возбуждённые в разделе описаний блока, не обрабатываются
    обработчиками этого же блока. Так, в следующем примере
    исключение останется необработанным.

    .. code:: ada run_button project=Courses.Intro_To_Ada.Exceptions.Be_Careful
        :class: ada-run-expect-failure

        with Ada.Text_IO; use Ada.Text_IO;
        with Ada.Exceptions;  use Ada.Exceptions;

        procedure Be_Careful is
           function Dangerous return Integer is
           begin
              raise Constraint_Error;
              return 42;
           end Dangerous;

        begin
           declare
              A : Integer := Dangerous;
           begin
              Put_Line (Integer'Image (A));
           exception
              when Constraint_Error =>
                 Put_Line ("error!");
           end;
        end Be_Careful;

    Это правило распространяется и на обработчики исключений
    верхнего уровня в теле текущей подпрограммы.

Предопределённые исключения
---------------------------

В Ada совсем немного предопределённых исключений:

-  Чаще всего встречается исключение :ada:`Constraint_Error`.
   Оно возбуждается в следующих случаях:

   -  при несовпадении границ и вообще при любом нарушении ограничений,
   -  при переполнении,
   -  при разыменовании пустой ссылки,
   -  при делении на нуль.

-  Исключение :ada:`Program_Error` встречается реже. Оно возбуждается
   в более сложных ситуациях, например при нарушении порядка
   предвыполнения и в некоторых случаях, когда удаётся обнаружить
   ошибочное выполнение программы.

-  Исключение :ada:`Storage_Error` связано с нехваткой памяти:

   -  при выделении памяти для объекта,
   -  при исчерпании стека.

-  Исключение :ada:`Tasking_Error` сигнализирует об ошибках, связанных
   с задачами, например о любой ошибке при активации задачи.

Не следует использовать предопределённые исключения для собственных
нужд. Иначе при возбуждении такого исключения будет трудно понять,
произошла ли ошибка при выполнении встроенной операции языка.
