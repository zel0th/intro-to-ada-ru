Стандартная библиотека: Строки
==============================

.. include:: ../../../global.txt

В предыдущих главах мы видели примеры кода с использованием типа
:ada:`String`. Это строка фиксированной длины, по сути, массив символов. Во
многих случаях этого типа данных достаточно для работы с текстом. Для более
сложной обработки текста в Ada предусмотрены ещё два вида строк.

-  *Ограниченные строки*, как и строки фиксированной длины, имеют максимальную
   длину. Её задают при создании экземпляра пакета. Ограниченные строки не
   являются массивами символов. Их текущая длина может меняться в пределах от
   нуля до заданного максимума.

-  *Неограниченные строки* тоже имеют переменную длину. При объявлении такой
   строки не требуется указывать максимальную длину, что даёт больше свободы
   при работе с текстом.

.. admonition:: Дополнительные сведения

    Хотя мы не задаём максимальную длину неограниченной строки, предел
    :arm:`установлен в Справочном руководстве <A-4-5>`.

        Объект типа :ada:`Unbounded_String` представляет собой строку типа
        :ada:`String` с нижней границей 1, длина которой в принципе может
        меняться от 0 до :ada:`Natural'Last`.

    Таким образом, неявный предел длины равен :ada:`Natural'Last`. Для
    ограниченных строк максимальную длину задают явно при создании
    экземпляра пакета :ada:`Generic_Bounded_Length`, как мы увидим
    :ref:`далее <Intro_Ada_Bounded_Strings>`.

    Различается и способ выделения памяти компилятором. При использовании
    GNAT память для ограниченных строк выделяется в стеке, а для
    неограниченных |mdash| в куче.

В следующих разделах мы рассмотрим различные типы строк и основные операции
над ними.

.. _Intro_Ada_String_Operations:

Операции со строками
--------------------

Операции со стандартными строками доступны в пакете :ada:`Ada.Strings.Fixed`.
Как мы уже знаем, стандартная строка представляет собой массив элементов типа
:ada:`Character` с *фиксированной длиной*. Отсюда и название дочернего пакета
|mdash| :ada:`Fixed`.

Начнём с двух простых операций. Функция :ada:`Count` подсчитывает число
вхождений подстроки в строку, а :ada:`Index` находит позицию вхождения.
Рассмотрим пример.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Find_Substring

    with Ada.Strings.Fixed; use Ada.Strings.Fixed;
    with Ada.Text_IO;       use Ada.Text_IO;

    procedure Show_Find_Substring is

       S   : String := "Hello" & 3 * " World";
       P   : constant String := "World";
       Idx : Natural;
       Cnt : Natural;
    begin
       Cnt := Ada.Strings.Fixed.Count
         (Source  => S,
          Pattern => P);

       Put_Line ("String: " & S);
       Put_Line ("Count for '" & P & "': "
                 & Natural'Image (Cnt));

       Idx := 0;
       for I in 1 .. Cnt loop
          Idx := Index
            (Source  => S,
             Pattern => P,
             From    => Idx + 1);

          Put_Line ("Found instance of '"
                    & P & "' at position: "
                    & Natural'Image (Idx));
       end loop;

    end Show_Find_Substring;

Мы инициализируем строку :ada:`S` с помощью умножения. Выражение :ada:`"Hello" & 3 * " World"` создаёт строку ``Hello World World World``. Затем мы вызываем
функцию ``Count``, чтобы узнать число вхождений слова :ada:`World` в :ada:`S`.
В цикле мы вызываем функцию :ada:`Index` и находим начальный индекс каждого
вхождения.

.. _Intro_Ada_String_Operations_Show_Find_Words:

В этом примере мы искали вхождения определённой подстроки. В следующем примере
мы извлечём из строки все слова. Для этого воспользуемся процедурой
:ada:`Find_Token` и укажем пробел в качестве разделителя.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Find_Words

    with Ada.Strings;       use Ada.Strings;
    with Ada.Strings.Fixed; use Ada.Strings.Fixed;
    with Ada.Strings.Maps;  use Ada.Strings.Maps;
    with Ada.Text_IO;       use Ada.Text_IO;

    procedure Show_Find_Words is

       S   : String := "Hello" & 3 * " World";
       F   : Positive;
       L   : Natural;
       I   : Natural := 1;

       Whitespace : constant Character_Set :=
         To_Set (' ');
    begin
       Put_Line ("String: " & S);
       Put_Line ("String length: "
                 & Integer'Image (S'Length));

       while I in S'Range loop
          Find_Token
            (Source  => S,
             Set     => Whitespace,
             From    => I,
             Test    => Outside,
             First   => F,
             Last    => L);

          exit when L = 0;

          Put_Line ("Found word instance at position "
                    & Natural'Image (F)
                    & ": '" & S (F .. L) & "'");
          --   & "-" & F'Img & "-" & L'Img

          I := L + 1;
       end loop;
    end Show_Find_Words;

Мы передаём процедуре :ada:`Find_Token` множество символов-разделителей. Это
значение типа :ada:`Character_Set` из пакета :ada:`Ada.Strings.Maps`. Функция
:ada:`To_Set` из того же пакета инициализирует множество :ada:`Whitespace`.
Затем в цикле мы вызываем :ada:`Find_Token`, чтобы найти начало каждого слова.
Значение :ada:`Outside` параметра :ada:`Test` означает, что мы ищем
последовательности символов, не входящих в множество :ada:`Whitespace`, то
есть слова. Выходные параметры :ada:`First` и :ada:`Last` процедуры
:ada:`Find_Token` задают границы найденной подстроки. Мы используем их для
вывода слова (:ada:`S (F .. L)`).

До сих пор мы только читали строки. Теперь рассмотрим операции, изменяющие их
содержимое.

+-----------------------+-----------------------------------------+
| Операция              | Описание                                |
+=======================+=========================================+
| Insert                | Вставка подстроки в строку              |
+-----------------------+-----------------------------------------+
| Overwrite             | Замена подстроки в строке               |
+-----------------------+-----------------------------------------+
| Delete                | Удаление подстроки                      |
+-----------------------+-----------------------------------------+
| Trim                  | Удаление пробелов по краям строки       |
+-----------------------+-----------------------------------------+

Все эти операции доступны и в виде функций, и в виде процедур. Функции создают
новую строку, а процедуры изменяют исходную строку на месте. Если при этом
нарушаются ограничения строки, процедура возбуждает исключение. Например, при
вставке двух символов (:ada:`"!!"`) в строку :ada:`S` из 10 символов получится
строка из 12 символов. Увеличить длину :ada:`S` нельзя, поскольку она
фиксирована. Один из способов сохранить длину :ada:`S` при вставке подстроки
|mdash| задать режим усечения. В следующем примере операции :ada:`Insert`,
:ada:`Overwrite` и :ada:`Delete` используются и как функции, и как процедуры.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Adapted_Strings

    with Ada.Strings;       use Ada.Strings;
    with Ada.Strings.Fixed; use Ada.Strings.Fixed;
    with Ada.Text_IO;       use Ada.Text_IO;

    procedure Show_Adapted_Strings is

       S   : String := "Hello World";
       P   : constant String := "World";
       N   : constant String := "Beautiful";

       procedure Display_Adapted_String
         (Source   : String;
          Before   : Positive;
          New_Item : String;
          Pattern  : String)
       is
          S_Ins_In : String := Source;
          S_Ovr_In : String := Source;
          S_Del_In : String := Source;

          S_Ins : String :=
            Insert (Source,
                    Before,
                    New_Item & " ");
          S_Ovr : String :=
            Overwrite (Source,
                       Before,
                       New_Item);
          S_Del : String :=
            Trim (Delete (Source,
                          Before,
                          Before +
                            Pattern'Length - 1),
                  Ada.Strings.Right);
       begin
          Insert (S_Ins_In,
                  Before,
                  New_Item,
                  Right);

          Overwrite (S_Ovr_In,
                     Before,
                     New_Item,
                     Right);

          Delete (S_Del_In,
                  Before,
                  Before + Pattern'Length - 1);

          Put_Line ("Original:  '"
                    & Source & "'");

          Put_Line ("Insert:    '"
                    & S_Ins  & "'");
          Put_Line ("Overwrite: '"
                    & S_Ovr  & "'");
          Put_Line ("Delete:    '"
                    & S_Del  & "'");

          Put_Line ("Insert    (in-place): '"
                    & S_Ins_In & "'");
          Put_Line ("Overwrite (in-place): '"
                    & S_Ovr_In & "'");
          Put_Line ("Delete    (in-place): '"
                    & S_Del_In & "'");
       end Display_Adapted_String;

       Idx : Natural;
    begin
       Idx := Index
         (Source  => S,
          Pattern => P);

       if Idx > 0 then
          Display_Adapted_String (S, Idx, N, P);
       end if;
    end Show_Adapted_Strings;

В этом примере мы находим начальный индекс подстроки :ada:`World` и выполняем
операции в этой позиции исходной строки. Процедура
:ada:`Display_Adapted_String` использует оба варианта каждой операции. Для
процедур :ada:`Insert` и :ada:`Overwrite` мы указываем усечение справа
(:ada:`Right`). Процедуре :ada:`Delete` мы передаём границы подстроки, которую
она заменит пробелами. К результату функции :ada:`Delete` мы применяем функцию
:ada:`Trim`, чтобы удалить пробелы в конце строки.

Ограничения строк фиксированной длины
-------------------------------------

Строки фиксированной длины удобны, когда их инициализируют при объявлении.
Однако, как мы видели в предыдущем разделе, при использовании процедур
возникают трудности, поскольку такие строки представляют собой массивы
символов. Следующий пример показывает, насколько громоздкой бывает
инициализация строки фиксированной длины после её объявления.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Char_Array

    with Ada.Text_IO;         use Ada.Text_IO;

    procedure Show_Char_Array is
       S : String (1 .. 15);
       --  Строки — массивы элементов Character
    begin
       S := "Hello          ";
       --  Другой вариант:
       --
       --  #1:
       --      S (1 .. 5)      := "Hello";
       --      S (6 .. S'Last) := (others => ' ');
       --
       --  #2:
       --      S := ('H', 'e', 'l', 'l', 'o',
       --            others => ' ');

       Put_Line ("String: " & S);
       Put_Line ("String Length: "
                 & Integer'Image (S'Length));
    end Show_Char_Array;

Здесь мы не можем просто написать :ada:`S := "Hello"`. Массив символов,
соответствующий литералу :ada:`"Hello"`, короче строки :ada:`S`. Поэтому
приходится добавлять пробелы в конце строки, чтобы её длина совпала с длиной
:ada:`S`. Как показано в примере, можно также инициализировать отдельный срез
(:ada:`S (1 .. 5)`) или явно перечислить символы в агрегате массива.

Когда строки инициализируются или обрабатываются во время выполнения, обычно
лучше использовать ограниченные или неограниченные строки. Эти типы не
являются массивами, поэтому описанных выше трудностей с ними не возникает.
Начнём с ограниченных строк.

.. _Intro_Ada_Bounded_Strings:

Ограниченные строки
-------------------

Ограниченные строки определены в настраиваемом пакете
:ada:`Ada.Strings.Bounded.Generic_Bounded_Length`. При создании экземпляра
пакета необходимо задать максимальную длину строки. Затем вы можете объявить
строки типа :ada:`Bounded_String`.

И у ограниченных строк, и у строк фиксированной длины есть верхний предел
длины. Однако ограниченные строки не являются массивами, поэтому их гораздо
проще инициализировать во время выполнения. Рассмотрим пример.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Bounded_String

    with Ada.Strings;         use Ada.Strings;
    with Ada.Strings.Bounded;
    with Ada.Text_IO;         use Ada.Text_IO;

    procedure Show_Bounded_String is
       package B_Str is new
         Ada.Strings.Bounded.Generic_Bounded_Length
           (Max => 15);
       use B_Str;

       S1, S2 : Bounded_String;

       procedure Display_String_Info
         (S : Bounded_String)
       is
       begin
          Put_Line ("String: " & To_String (S));
          Put_Line ("String Length: "
                    & Integer'Image (Length (S)));
          --  String:
          --          S'Length допустим
          --  Bounded_String:
          --     S'Length — ошибка компиляции:
          --     ограниченные строки
          --     не являются массивами!

          Put_Line ("Max.   Length: "
                    & Integer'Image (Max_Length));
       end Display_String_Info;

    begin
       S1 := To_Bounded_String ("Hello");
       Display_String_Info (S1);

       S2 := To_Bounded_String ("Hello World");
       Display_String_Info (S2);

       S1 := To_Bounded_String
         ("Something longer to say here...",
          Right);
       Display_String_Info (S1);
    end Show_Bounded_String;

Во время выполнения программы мы можем многократно присваивать новые значения
переменным :ada:`S1` и :ada:`S2`. Функция :ada:`To_Bounded_String` преобразует
строку фиксированной длины в ограниченную строку, а :ada:`To_String` выполняет
обратное преобразование. Если длина входной строки превышает заданный предел,
вызов :ada:`To_Bounded_String` возбуждает исключение. Чтобы этого избежать,
зададим режим усечения (:ada:`Right` в нашем примере).

Ограниченные строки не являются массивами, поэтому нельзя использовать
атрибут :ada:`'Length`, как это было для строк фиксированной длины. Вместо
этого вызывается функция :ada:`Length`, которая возвращает длину
ограниченной строки. Константа :ada:`Max_Length` представляет максимальную
длину ограниченной строки, заданную при настройке экземпляра пакета.

После инициализации ограниченной строки мы можем с ней работать. Например, с
помощью :ada:`Append` мы добавляем к ней другую строку, а с помощью оператора
:ada:`&` выполняем конкатенацию ограниченных строк.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Bounded_String_Op

    with Ada.Strings;         use Ada.Strings;
    with Ada.Strings.Bounded;
    with Ada.Text_IO;         use Ada.Text_IO;

    procedure Show_Bounded_String_Op is
       package B_Str is new
         Ada.Strings.Bounded.Generic_Bounded_Length
           (Max => 30);
       use B_Str;

       S1, S2 : Bounded_String;
    begin
       S1 := To_Bounded_String ("Hello");
       --  Другой вариант:
       --
       --  A := Null_Bounded_String & "Hello";

       Append (S1, " World");
       --  Другой вариант:
       --    Append (A, " World", Right);

       Put_Line ("String: " & To_String (S1));

       S2 := To_Bounded_String ("Hello!");
       S1 := S1 & " " & S2;
       Put_Line ("String: " & To_String (S1));
    end Show_Bounded_String_Op;

Мы можем инициализировать ограниченную строку пустой строкой,
используя константу :ada:`Null_Bounded_String`. Кроме того, можно
использовать процедуру :ada:`Append` и указать режим усечения,
как в случае с функцией :ada:`To_Bounded_String`.

.. _Intro_Ada_Unbounded_Strings:

Неограниченные строки
---------------------

Неограниченные строки определены в пакете :ada:`Ada.Strings.Unbounded`. Этот
пакет *не* является настраиваемым. Поэтому, в отличие от случая с
ограниченными строками, перед использованием типа :ada:`Unbounded_String`
создавать экземпляр пакета не требуется.

Неограниченные строки похожи на ограниченные, но сами подстраиваются под длину
входной строки. Если присвоить переменной сначала строку из 10 символов, а
затем строку из 50 символов, контейнер сам выделит память для хранения новой
строки. Как правило, разработчику не приходится заботиться о выделении памяти.
Усечение также не требуется.

Инициализация неограниченных строк почти не отличается от инициализации
ограниченных. Рассмотрим пример.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Unbounded_String

    with Ada.Text_IO; use Ada.Text_IO;
    with Ada.Strings; use Ada.Strings;

    with Ada.Strings.Unbounded;
    use  Ada.Strings.Unbounded;

    procedure Show_Unbounded_String is
       S1, S2 : Unbounded_String;

       procedure Display_String_Info
         (S : Unbounded_String)
       is
       begin
          Put_Line ("String: " & To_String (S));
          Put_Line ("String Length: "
                    & Integer'Image (Length (S)));
       end Display_String_Info;
    begin
       S1 := To_Unbounded_String ("Hello");
       --  Другой вариант:
       --
       --  A := Null_Unbounded_String & "Hello";

       Display_String_Info (S1);

       S2 := To_Unbounded_String ("Hello World");
       Display_String_Info (S2);

       S1 := To_Unbounded_String
               ("Something longer to say here...");
       Display_String_Info (S1);
    end Show_Unbounded_String;

Как и в случае с ограниченными строками, мы можем несколько раз присваивать
значения переменным :ada:`S1` и :ada:`S2` во время выполнения программы.
Функции :ada:`To_Unbounded_String` и :ada:`To_String` преобразуют строки
фиксированной длины в неограниченные строки и обратно. В этом случае усечение
не требуется.

Как и для ограниченных строк, можно использовать процедуру :ada:`Append` и
оператор :ada:`&` для неограниченных строк. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Strings.Show_Unbounded_String_Op

    with Ada.Text_IO; use Ada.Text_IO;

    with Ada.Strings.Unbounded;
    use  Ada.Strings.Unbounded;

    procedure Show_Unbounded_String_Op is
       S1, S2 : Unbounded_String :=
                  Null_Unbounded_String;
    begin
       S1 := S1 & "Hello";
       S2 := S2 & "Hello!";

       Append (S1, " World");
       Put_Line ("String: " & To_String (S1));

       S1 := S1 & " " & S2;
       Put_Line ("String: " & To_String (S1));
    end Show_Unbounded_String_Op;

В этом примере мы соединяем неограниченные строки :ada:`S1` и :ada:`S2` со
строками :ada:`"Hello"` и :ada:`"Hello!"` соответственно. Кроме того, мы
используем процедуру :ada:`Append`, как и в примере с ограниченными строками.
