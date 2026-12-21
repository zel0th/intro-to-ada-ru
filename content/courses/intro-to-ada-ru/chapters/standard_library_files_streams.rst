Стандартная библиотека: Файлы и потоки
======================================

.. include:: ../../../global.txt

В Ada предусмотрено несколько способов файлового ввода-вывода (I/O).

-  *Текстовый* ввод-вывод служит для работы с текстовыми файлами и вывода
   информации на консоль.

-  *Последовательный* ввод-вывод позволяет последовательно записывать в
   двоичный файл и читать из него данные одного типа.

-  *Прямой* ввод-вывод тоже работает с данными одного типа в двоичном формате,
   но обеспечивает доступ к любой позиции в файле.

-  *Потоковый* ввод-вывод позволяет хранить в одном двоичном файле данные
   разных типов, включая объекты неограниченных типов.

В таблице приведены основные характеристики каждого способа.

+----------------+------------+--------------+-----------------+
| Способ ввода-  | Формат     | Произвольный | Типы данных     |
| вывода         |            | доступ       |                 |
+================+============+==============+=================+
| Text I/O       | текст      |              | строковый тип   |
+----------------+------------+--------------+-----------------+
| Sequential I/O | двоичный   |              | один тип        |
+----------------+------------+--------------+-----------------+
| Direct I/O     | двоичный   | |check|      | один тип        |
+----------------+------------+--------------+-----------------+
| Stream I/O     | двоичный   | |check|      | несколько типов |
+----------------+------------+--------------+-----------------+

В следующих разделах мы подробно обсудим эти средства ввода-вывода.

Текстовый ввод-вывод
--------------------

В большинстве примеров этого курса мы использовали процедуру :ada:`Put_Line`
для вывода информации на консоль. У этой процедуры есть и вариант с параметром
типа :ada:`File_Type`. Например, явно задав этот параметр, вы можете выбрать
стандартный поток вывода (:ada:`Standard_Output`) или стандартный поток ошибок
(:ada:`Standard_Error`).

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Std_Text_Out

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Std_Text_Out is
    begin
       Put_Line (Standard_Output, "Hello World #1");
       Put_Line (Standard_Error,  "Hello World #2");
    end Show_Std_Text_Out;

С помощью этого параметра вы также можете записывать информацию в любой
текстовый файл. Чтобы создать новый файл для записи, используйте процедуру
:ada:`Create`. Она инициализирует объект типа :ada:`File_Type`, который затем
можно передать в :ada:`Put_Line` вместо :ada:`Standard_Output`. Закончив
запись, закройте файл вызовом процедуры :ada:`Close`.

Аналогичным образом читают информацию из текстового файла. При открытии файла
укажите режим чтения (:ada:`In_File`). Для чтения строки вместо процедуры
:ada:`Put_Line` вызовите функцию :ada:`Get_Line`.

Рассмотрим пример, в котором программа записывает информацию в новый текстовый
файл, а затем считывает её из того же файла.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Simple_Text_File_IO

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Text_File_IO is
       F         : File_Type;
       File_Name : constant String := "simple.txt";
    begin
       Create (F, Out_File, File_Name);
       Put_Line (F, "Hello World #1");
       Put_Line (F, "Hello World #2");
       Put_Line (F, "Hello World #3");
       Close (F);

       Open (F, In_File, File_Name);
       while not End_Of_File (F) loop
          Put_Line (Get_Line (F));
       end loop;
       Close (F);
    end Show_Simple_Text_File_IO;

Помимо процедур :ada:`Create` и :ada:`Close`, в стандартной библиотеке есть
процедура :ada:`Reset`. Для файла, открытого в режиме :ada:`Out_File`, она
стирает всё содержимое. Рассмотрим пример.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Text_File_Reset

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Text_File_Reset is
       F         : File_Type;
       File_Name : constant String := "simple.txt";
    begin
       Create (F, Out_File, File_Name);
       Put_Line (F, "Hello World #1");
       Reset (F);
       Put_Line (F, "Hello World #2");
       Close (F);

       Open (F, In_File, File_Name);
       while not End_Of_File (F) loop
          Put_Line (Get_Line (F));
       end loop;
       Close (F);
    end Show_Text_File_Reset;

Запустив эту программу, мы увидим, что первая строка (:ada:`"Hello World #1"`)
исчезла из файла. Мы успели записать её, но вызов :ada:`Reset` стёр запись.

Существующий файл можно открыть и для добавления данных в конец. Для этого
вызовите процедуру :ada:`Open` с параметром :ada:`Append_File`.

Если указанный файл не найден, процедура :ada:`Open` возбуждает исключение.
Поэтому при открытии файла следует предусмотреть обработку исключений. В
следующем примере программа удаляет файл, а затем пытается открыть его для
чтения.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Text_File_Input_Except

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Text_File_Input_Except is
       F         : File_Type;
       File_Name : constant String := "simple.txt";
    begin
       --  Создаём выходной файл и удаляем его
       Create (F, Out_File, File_Name);
       Delete (F);

       --  Пробуем открыть удалённый файл
       Open (F, In_File, File_Name);
       Close (F);
    exception
       when Name_Error =>
          Put_Line ("File does not exist");
       when others =>
          Put_Line
            ("Error while processing input file");
    end Show_Text_File_Input_Except;

В этом примере мы создаём файл вызовом :ada:`Create` и удаляем его вызовом
:ada:`Delete`. После вызова процедуры :ada:`Delete` объект типа
:ada:`File_Type` уже не связан с открытым файлом. Попытка открыть
несуществующий файл возбуждает исключение :ada:`Name_Error`.

Последовательный ввод-вывод
---------------------------

В предыдущем разделе мы рассмотрели работу с текстовыми файлами. Теперь
перейдём к двоичным файлам. Начнём с настраиваемого пакета
:ada:`Ada.Sequential_IO`. Сначала нужно создать экземпляр пакета для того типа
данных, который мы собираемся читать и записывать. Затем можно использовать те
же процедуры, что и в предыдущем разделе, |mdash| :ada:`Create`, :ada:`Open`,
:ada:`Close`, :ada:`Reset` и :ada:`Delete`. Вместо :ada:`Get_Line` и
:ada:`Put_Line` следует вызывать процедуры :ada:`Read` и :ada:`Write`.

В следующем примере мы создаём экземпляр пакета :ada:`Ada.Sequential_IO` для
чисел с плавающей запятой.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Seq_Float_IO

    with Ada.Text_IO;
    with Ada.Sequential_IO;

    procedure Show_Seq_Float_IO is
       package Float_IO is
         new Ada.Sequential_IO (Float);
       use Float_IO;

       F         : Float_IO.File_Type;
       File_Name : constant String :=
                     "float_file.bin";
    begin
       Create (F, Out_File, File_Name);
       Write (F,  1.5);
       Write (F,  2.4);
       Write (F,  6.7);
       Close (F);

       declare
          Value : Float;
       begin
          Open (F, In_File, File_Name);
          while not End_Of_File (F) loop
             Read (F, Value);
             Ada.Text_IO.Put_Line
               (Float'Image (Value));
          end loop;
          Close (F);
       end;
    end Show_Seq_Float_IO;

Тот же подход применяется для чтения и записи сложных структур данных. В
следующем примере запись содержит логическое значение типа :ada:`Boolean` и
число с плавающей запятой типа :ada:`Float`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Seq_Rec_IO

    with Ada.Text_IO;
    with Ada.Sequential_IO;

    procedure Show_Seq_Rec_IO is
       type Num_Info is record
          Valid : Boolean := False;
          Value : Float;
       end record;

       procedure Put_Line (N : Num_Info) is
       begin
          if N.Valid then
             Ada.Text_IO.Put_Line
               ("(ok,     "
                & Float'Image (N.Value) & ")");
          else
             Ada.Text_IO.Put_Line
               ("(not ok,  -----------)");
          end if;
       end Put_Line;

       package Num_Info_IO is new
         Ada.Sequential_IO (Num_Info);
       use Num_Info_IO;

       F         : Num_Info_IO.File_Type;
       File_Name : constant String :=
                     "float_file.bin";
    begin
       Create (F, Out_File, File_Name);
       Write (F,  (True,  1.5));
       Write (F,  (False, 2.4));
       Write (F,  (True,  6.7));
       Close (F);

       declare
          Value : Num_Info;
       begin
          Open (F, In_File, File_Name);
          while not End_Of_File (F) loop
             Read (F, Value);
             Put_Line (Value);
          end loop;
          Close (F);
       end;
    end Show_Seq_Rec_IO;

Как показывает пример, для записи достаточно создать экземпляр пакета
:ada:`Ada.Sequential_IO` с соответствующим типом. После этого операции
файлового ввода-вывода выполняются так же, как для чисел с плавающей запятой.

Прямой ввод-вывод
-----------------

Пакет :ada:`Ada.Direct_IO` обеспечивает прямой ввод-вывод. Он похож на
последовательный, но допускает обращение к любой позиции в файле. Настройка
пакета и большинство операций почти не отличаются от уже знакомых нам. Чтобы
перевести приложение :ada:`Show_Seq_Float_IO` из предыдущего раздела на прямой
ввод-вывод, достаточно при настройке пакета заменить :ada:`Ada.Sequential_IO`
на :ada:`Ada.Direct_IO`. Вот новый исходный код.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Dir_Float_IO

    with Ada.Text_IO;
    with Ada.Direct_IO;

    procedure Show_Dir_Float_IO is
       package Float_IO is new Ada.Direct_IO (Float);
       use Float_IO;

       F         : Float_IO.File_Type;
       File_Name : constant String :=
                     "float_file.bin";
    begin
       Create (F, Out_File, File_Name);
       Write (F,  1.5);
       Write (F,  2.4);
       Write (F,  6.7);
       Close (F);

       declare
          Value : Float;
       begin
          Open (F, In_File, File_Name);
          while not End_Of_File (F) loop
             Read (F, Value);
             Ada.Text_IO.Put_Line
               (Float'Image (Value));
          end loop;
          Close (F);
       end;
    end Show_Dir_Float_IO;

В отличие от последовательного ввода-вывода, прямой ввод-вывод позволяет
обратиться к любой позиции в файле. Отдельного режима добавления в конец файла
здесь нет. Зато есть режим :ada:`Inout_File`, в котором один и тот же объект
типа :ada:`File_Type` служит и для чтения, и для записи.

Чтобы перейти к нужной позиции в файле, задайте новый индекс вызовом процедуры
:ada:`Set_Index`. Функция :ada:`Index` возвращает текущий индекс. Рассмотрим
пример.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Dir_Float_In_Out_File

    with Ada.Text_IO;
    with Ada.Direct_IO;

    procedure Show_Dir_Float_In_Out_File is
       package Float_IO is new Ada.Direct_IO (Float);
       use Float_IO;

       F         : Float_IO.File_Type;
       File_Name : constant String :=
                     "float_file.bin";
    begin
       --  Открываем файл для чтения и записи
       Create (F, Inout_File, File_Name);
       Write (F,  1.5);
       Write (F,  2.4);
       Write (F,  6.7);

       --  Возвращаем индекс на одну позицию
       --  назад и перезаписываем значение
       Set_Index (F, Index (F) - 1);
       Write (F,  7.7);

       declare
          Value : Float;
       begin
          --  Устанавливаем индекс в начало файла
          Set_Index (F, 1);

          while not End_Of_File (F) loop
             Read (F, Value);
             Ada.Text_IO.Put_Line
               (Float'Image (Value));
          end loop;
          Close (F);
       end;
    end Show_Dir_Float_In_Out_File;

Запустив этот пример, мы увидим, что вместо первоначального значения ``6.7`` в
файле хранится ``7.7``. Перед очередной записью мы вернули индекс на
предыдущую позицию и тем самым перезаписали значение.

В этом примере мы использовали режим :ada:`Inout_File`. Поэтому перед чтением
нам достаточно было вернуть индекс в начало файла (:ada:`Set_Index (F, 1)`).
Закрывать файл и заново открывать его для чтения не пришлось.

Потоковый ввод-вывод
--------------------

Оба рассмотренных способа работы с двоичными файлами, последовательный и
прямой, рассчитаны на один тип данных, указанный при настройке пакета. Это
может быть и массив, и запись с большим числом полей. Однако для работы с
файлами, содержащими данные разных типов или объекты неограниченного типа,
этих средств недостаточно. В таком случае используют потоковый ввод-вывод.

Потоковый ввод-вывод имеет некоторые общие черты с предыдущими способами. Мы
по-прежнему используем процедуры :ada:`Create`, :ada:`Open` и :ada:`Close`.
Однако для доступа к данным вместо самого объекта типа :ada:`File_Type` нам
понадобится ссылка на поток типа :ada:`Stream_Access`. Для чтения и записи мы
используем атрибуты :ada:`'Read` и :ada:`'Write` соответствующих типов данных.

Рассмотрим вариант процедуры :ada:`Show_Dir_Float_IO` из предыдущего раздела,
в котором прямой ввод-вывод заменён потоковым.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_Float_Stream

    with Ada.Text_IO;

    with Ada.Streams.Stream_IO;
    use  Ada.Streams.Stream_IO;

    procedure Show_Float_Stream is
       F         : File_Type;
       S         : Stream_Access;
       File_Name : constant String :=
                     "float_file.bin";
    begin
       Create (F, Out_File, File_Name);
       S := Stream (F);

       Float'Write (S, 1.5);
       Float'Write (S, 2.4);
       Float'Write (S, 6.7);

       Close (F);

       declare
          Value : Float;
       begin
          Open (F, In_File, File_Name);
          S := Stream (F);

          while not End_Of_File (F) loop
             Float'Read (S, Value);
             Ada.Text_IO.Put_Line
               (Float'Image (Value));
          end loop;
          Close (F);
       end;
    end Show_Float_Stream;

После вызова :ada:`Create` мы получаем значение типа :ada:`Stream_Access` с
помощью функции :ada:`Stream`. Затем через этот поток записываем данные в файл
с помощью атрибута :ada:`'Write` типа :ada:`Float`. Закрыв файл и вновь открыв
его для чтения, мы снова получаем значение типа :ada:`Stream_Access` и читаем
данные с помощью атрибута :ada:`'Read` типа :ada:`Float`.

Потоки позволяют хранить в одном файле данные разных типов. С их помощью вы
также можете читать и записывать объекты неограниченных типов, например
строки. В этом случае следует использовать атрибуты :ada:`'Input` и
:ada:`'Output` соответствующего типа. Они позволяют читать и записывать вместе
с данными объекта сведения о его границах или дискриминантах.

В следующем примере в одном файле хранятся строки разной длины и числа с
плавающей запятой.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Files_Streams.Show_String_Stream

    with Ada.Text_IO;

    with Ada.Streams.Stream_IO;
    use  Ada.Streams.Stream_IO;

    procedure Show_String_Stream is
       F         : File_Type;
       S         : Stream_Access;
       File_Name : constant String :=
                     "float_file.bin";

       procedure Output (S  : Stream_Access;
                         FV : Float;
                         SV : String) is
       begin
          String'Output (S, SV);
          Float'Output (S,  FV);
       end Output;

       procedure Input_Display (S : Stream_Access) is
          SV : String := String'Input (S);
          FV : Float  := Float'Input (S);
       begin
          Ada.Text_IO.Put_Line (Float'Image (FV)
                                & " --- " & SV);
       end Input_Display;

    begin
       Create (F, Out_File, File_Name);
       S := Stream (F);

       Output (S, 1.5, "Hi!!");
       Output (S, 2.4, "Hello world!");
       Output (S, 6.7, "Something longer here...");

       Close (F);

       Open (F, In_File, File_Name);
       S := Stream (F);

       while not End_Of_File (F) loop
          Input_Display (S);
       end loop;
       Close (F);

    end Show_String_Stream;

При потоковом вводе-выводе в файл не записываются сведения о типе данных. Если
файл содержит данные разных типов, при чтении типы должны следовать в том же
порядке, что и при записи. Иначе данные будут прочитаны неверно. Строгая
типизация в этом случае не поможет. Чтобы соблюдать единый формат файла,
удобно выделить операции чтения и записи в небольшие подпрограммы, как в
примере выше.

Как и прямой ввод-вывод, потоковый ввод-вывод позволяет обратиться к любой
позиции в файле. При этом нужно особенно внимательно следить за тем, чтобы
новый индекс указывал на начало данных ожидаемого типа.
