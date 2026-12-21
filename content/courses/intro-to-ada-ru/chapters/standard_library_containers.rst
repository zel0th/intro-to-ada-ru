.. _Intro_Ada_Containers:

Стандартная библиотека: Контейнеры
==================================

.. include:: ../../../global.txt

В предыдущих главах мы использовали массивы, чтобы объединить несколько
объектов одного типа. Во многих случаях для работы с группой объектов
достаточно массива. Однако иногда требуются большая гибкость и более сложные
операции. Для таких случаев в стандартной библиотеке Ada предусмотрены
контейнеры, например векторы и множества.

Здесь мы познакомимся с контейнерами. Список всех контейнеров, доступных в
Ada, см. в :ref:`приложении B <Intro_Ada_Containers_Table>`.

Векторы
-------

В следующих разделах мы рассмотрим создание экземпляра пакета, инициализацию
вектора и операции как с отдельными элементами, так и с векторами в целом.

Создание экземпляра
~~~~~~~~~~~~~~~~~~~

Следующий пример показывает, как настроить пакет и объявить вектор :ada:`V`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Inst

    with Ada.Containers.Vectors;

    procedure Show_Vector_Inst is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       V : Integer_Vectors.Vector;
    begin
       null;
    end Show_Vector_Inst;

Контейнеры основаны на настраиваемых пакетах, поэтому мы не можем просто
объявить вектор, как если бы объявляли массив определённого типа:

.. code-block:: ada

       A : array (1 .. 10) of Integer;

Сначала нужно создать экземпляр одного из таких пакетов. С помощью :ada:`with`
мы подключаем пакет контейнера (в данном случае :ada:`Ada.Containers.Vectors`)
и настраиваем его на нужный тип. Только после этого мы можем объявить вектор,
используя тип из полученного экземпляра пакета. Такая настройка необходима для
любого контейнера стандартной библиотеки.

При создании экземпляра :ada:`Integer_Vectors` мы задаём тип элементов
вектора, передавая :ada:`Integer` в качестве параметра :ada:`Element_Type`.
Выбрав :ada:`Natural` в качестве :ada:`Index_Type`, мы разрешаем использовать
в качестве индексов все неотрицательные целые числа этого подтипа. При желании
мы могли бы задать более узкий диапазон.

Инициализация
~~~~~~~~~~~~~

Один из способов инициализации вектора |mdash| конкатенация элементов. Для
этого мы используем оператор :ada:`&`, как показано в следующем примере.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Init

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Init is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       V : Vector := 20 & 10 & 0 & 13;
    begin
       Put_Line ("Vector has "
                 & Count_Type'Image (V.Length)
                 & " elements");
    end Show_Vector_Init;

Мы указываем :ada:`use Integer_Vectors`, чтобы получить прямой доступ к типам
и операциям из созданного экземпляра пакета. В этом примере мы знакомимся ещё
с одной операцией над вектором. Функция :ada:`Length` возвращает количество
элементов в векторе. Поскольку :ada:`Vector` |mdash| теговый тип, доступна
точечная нотация. Мы можем написать как :ada:`V.Length`, так и :ada:`Length (V)`.

Добавление элементов в начало и конец вектора
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Вы добавляете элементы в вектор с помощью операций :ada:`Prepend` и
:ada:`Append`. Как следует из названий, эти операции добавляют элементы
в начало или конец вектора соответственно. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Append

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Append is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       V : Vector;
    begin
       Put_Line ("Appending some elements "
                 & "to the vector...");
       V.Append (20);
       V.Append (10);
       V.Append (0);
       V.Append (13);
       Put_Line ("Finished appending.");

       Put_Line ("Prepending some elements"
                 & "to the vector...");
       V.Prepend (30);
       V.Prepend (40);
       V.Prepend (100);
       Put_Line ("Finished prepending.");

       Put_Line ("Vector has "
                 & Count_Type'Image (V.Length)
                 & " elements");
    end Show_Vector_Append;

В результате элементы вектора располагаются в следующем порядке: (100, 40, 30,
20, 10, 0, 13).

Справочное руководство устанавливает следующие требования к сложности операций
в худшем случае.

-  O(log N) для операции :ada:`Append`.

-  O(N log N) для операции :ada:`Prepend`.

Доступ к первому и последнему элементам
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

.. raw:: latex

    \setlength{\parskip}{4.8pt plus 1pt minus .5pt}

Мы получаем доступ к первому и последнему элементам вектора с помощью
функций :ada:`First_Element` и :ada:`Last_Element`. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_First_Last_Element

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_First_Last_Element is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       function Img (I : Integer)    return String
         renames Integer'Image;
       function Img (I : Count_Type) return String
         renames Count_Type'Image;

       V : Vector := 20 & 10 & 0 & 13;
    begin
       Put_Line ("Vector has "
                 & Img (V.Length)
                 & " elements");

       --  С помощью V.First_Element
       --  получаем первый элемент
       Put_Line ("First element is "
                 & Img (V.First_Element));

       --  С помощью V.Last_Element
       --  получаем последний элемент
       Put_Line ("Last element is "
                 & Img (V.Last_Element));
    end Show_Vector_First_Last_Element;

Вы можете поменять элементы местами с помощью процедуры :ada:`Swap`. Для этого
нужно передать ей *курсоры* на первый и последний элементы вектора, полученные
с помощью функций :ada:`First` и :ada:`Last`. Курсор служит для перебора
элементов контейнера и обращения к отдельным элементам.

Вот как с помощью этих операций поменять местами первый и последний элементы
вектора.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_First_Last_Element

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_First_Last_Element is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       function Img (I : Integer) return String
         renames Integer'Image;

       V : Vector := 20 & 10 & 0 & 13;
    begin
       --  Функции V.First и V.Last возвращают
       --  курсоры на первый и последний элементы.
       --  Вызов V.Swap меняет элементы местами.
       V.Swap (V.First, V.Last);

       Put_Line ("First element is now "
                 & Img (V.First_Element));
       Put_Line ("Last element is now "
                 & Img (V.Last_Element));
    end Show_Vector_First_Last_Element;

Итерация
~~~~~~~~

Самый простой способ перебрать элементы контейнера |mdash| использовать цикл
:ada:`for E of Our_Container`. На каждом шаге :ada:`E` служит ссылкой на
текущий элемент, так что с ним можно работать непосредственно. Рассмотрим
пример.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Iteration

    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Iteration is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       function Img (I : Integer) return String
         renames Integer'Image;

       V : Vector := 20 & 10 & 0 & 13;
    begin
       Put_Line ("Vector elements are: ");

       --
       --  Перебираем элементы в цикле for ... of
       --
       for E of V loop
          Put_Line ("- " & Img (E));
       end loop;

    end Show_Vector_Iteration;

Этот код отображает каждый элемент вектора :ada:`V`.

Поскольку у нас есть ссылка, мы можем как вывести значение элемента, так и
изменить его. Например, запишем цикл, который прибавляет единицу к каждому
элементу вектора :ada:`V`.

.. code-block:: ada

       for E of V loop
          E := E + 1;
       end loop;

Для доступа к элементам вектора можно также использовать индексы. Как и при
переборе элементов массива, мы используем цикл :ada:`for I in <range>`.
Границы диапазона задают :ada:`V.First_Index` и :ada:`V.Last_Index`. К
текущему элементу мы обращаемся с помощью индекса, как в массиве, |mdash|
:ada:`V (I)`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Index_Iteration

    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Index_Iteration is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       V : Vector := 20 & 10 & 0 & 13;
    begin
       Put_Line ("Vector elements are: ");

       --
       --  Перебираем индексы в цикле
       --  for I in ...
       --
       for I in V.First_Index .. V.Last_Index loop
          --  Выводим текущий индекс I
          Put ("- ["
               & Extended_Index'Image (I)
               & "] ");

          Put (Integer'Image (V (I)));

          --  Элемент с текущим индексом I
          --  можно также получить, вызвав
          --  функцию V.Element (I)

          New_Line;
       end loop;

    end Show_Vector_Index_Iteration;

Здесь мы выводим не только элементы вектора, но и каждый индекс :ada:`I`, как
и при работе с массивом. Для доступа к элементу подходит и краткая запись
:ada:`V (I)`, и вызов функции :ada:`V.Element (I)`. Запись :ada:`V.I`
недопустима.

Как упоминалось в предыдущем разделе, для перебора элементов контейнера можно
использовать курсоры. Функция :ada:`Iterate` позволяет получить курсор для
каждой позиции вектора. Соответствующий цикл начинается с :ada:`for C in V.Iterate loop`. Как и в предыдущем примере, мы обращаемся к текущему элементу
с помощью операции индексирования, но теперь в скобках указываем курсор
|mdash| :ada:`V (C)`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Cursor_Iteration

    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Cursor_Iteration is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       V : Vector := 20 & 10 & 0 & 13;
    begin
       Put_Line ("Vector elements are: ");

       --
       --  Перебираем элементы с помощью курсора
       --
       for C in V.Iterate loop
          --  Функция To_Index возвращает индекс,
          --  соответствующий позиции курсора
          Put ("- ["
               & Extended_Index'Image (To_Index (C))
               & "] ");

          Put (Integer'Image (V (C)));

          --  Чтобы получить элемент вектора
          --  в позиции курсора, можно также
          --  вызвать Element (C)

          New_Line;
       end loop;

       --  Ещё один способ перебора —
       --  с помощью цикла while:
       --
       --  declare
       --     C : Cursor := V.First;
       --  begin
       --     while C /= No_Element loop
       --        обработка элемента...
       --
       --        C := Next (C);
       --     end loop;
       --  end;

    end Show_Vector_Cursor_Iteration;

Вместо :ada:`V (C)` для доступа к элементу в цикле мы могли бы использовать
более длинную запись :ada:`Element (C)`. В этом примере мы используем функцию
:ada:`To_Index` для получения индекса, соответствующего текущему курсору.

Как показано в комментариях после цикла, для прохода по вектору также подходит
цикл :ada:`while ... loop`. В этом случае мы начинаем с курсора на первый
элемент (его возвращает :ada:`V.First`), а затем вызываем :ada:`Next (C)` для
перехода к каждому следующему элементу. После последнего элемента функция
:ada:`Next (C)` возвращает :ada:`No_Element`.

И индексы, и курсоры дают прямой доступ к элементам вектора для их изменения.
Рассмотрим оба варианта.

.. code-block:: ada

       --  Изменяем элементы по индексу
       for I in V.First_Index .. V.Last_Index loop
          V (I) := V (I) + 1;
       end loop;

       --  Изменяем элементы по курсору
       for C in V.Iterate loop
          V (C) := V (C) + 1;
       end loop;

Справочное руководство требует, чтобы сложность доступа к элементу в худшем
случае составляла O(log N).

Другой способ изменения элементов вектора |mdash| использовать *процедуру
обработки*, которая принимает отдельный элемент и выполняет над ним
необходимые действия. При вызове :ada:`Update_Element` передайте курсор и
ссылку на процедуру обработки, как показано в примере.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Update

    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Update is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       procedure Add_One (I : in out Integer) is
       begin
          I := I + 1;
       end Add_One;

       V : Vector := 20 & 10 & 12;
    begin
       --
       --  Обработка с помощью V.Update_Element
       --
       for C in V.Iterate loop
          V.Update_Element (C, Add_One'Access);
       end loop;

    end Show_Vector_Update;

Поиск и изменение элементов
~~~~~~~~~~~~~~~~~~~~~~~~~~~

Вы можете найти определённый элемент в векторе и получить его индекс.
Функция :ada:`Find_Index` вернёт индекс первого элемента, соответствующего
искомому значению. В качестве альтернативы вы можете использовать
:ada:`Find`, чтобы получить курсор, ссылающийся на этот элемент. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Find_Vector_Element

    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Find_Vector_Element is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       V : Vector := 20 & 10 & 0 & 13;
       Idx : Extended_Index;
       C   : Cursor;
    begin
       --  С помощью Find_Index получаем индекс
       --  элемента со значением 10
       Idx := V.Find_Index (10);
       Put_Line ("Index of element with value 10 is "
                 & Extended_Index'Image (Idx));

       --  С помощью Find получаем курсор
       --  на элемент со значением 13
       C   := V.Find (13);
       Idx := To_Index (C);
       Put_Line ("Index of element with value 13 is "
                 & Extended_Index'Image (Idx));
    end Show_Find_Vector_Element;

Как мы видели в предыдущем разделе, к элементам вектора можно обратиться
напрямую по индексу или курсору. Недопустимый индекс или курсор приведёт к
исключению, поэтому результат поиска следует предварительно проверить. В нашем
примере :ada:`Find_Index` и :ada:`Find` могут не найти элемент в векторе.
Чтобы обнаружить такую ситуацию, мы сравниваем индекс с :ada:`No_Index` или
курсор с :ada:`No_Element`.

.. code-block:: ada

       --  Изменяем элемент по индексу
       if Idx /= No_Index then
          V (Idx) := 11;
       end if;

       --  Изменяем элемент по курсору
       if C /= No_Element then
          V (C) := 14;
       end if;

Вместо :ada:`V (C) := 14` мы могли бы использовать более длинную запись
:ada:`V.Replace_Element (C, 14)`.

Вставка элементов
~~~~~~~~~~~~~~~~~

В предыдущих разделах мы рассмотрели два способа добавления элементов в
вектор.

-  С помощью оператора конкатенации (:ada:`&`) при объявлении вектора.

-  Вызовом процедур :ada:`Prepend` и :ada:`Append`.

Иногда требуется вставить элемент в определённое место, например перед
заданным элементом вектора. Для этого служит процедура :ada:`Insert`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Insert

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Insert is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       procedure Show_Elements (V : Vector) is
       begin
          New_Line;
          Put_Line ("Vector has "
                    & Count_Type'Image (V.Length)
                    & " elements");

          if not V.Is_Empty then
             Put_Line ("Vector elements are: ");
             for E of V loop
                Put_Line ("- " & Integer'Image (E));
             end loop;
          end if;
       end Show_Elements;

       V : Vector := 20 & 10 & 12;
       C : Cursor;
    begin
       Show_Elements (V);

       New_Line;
       Put_Line ("Adding element with value 9");
       Put_Line ("  (before 10)...");

       --
       --  Вызовом V.Insert вставляем
       --  элемент в вектор
       --
       C := V.Find (10);
       if C /= No_Element then
          V.Insert (C, 9);
       end if;

       Show_Elements (V);

    end Show_Vector_Insert;

В этом примере мы ищем элемент со значением 10. Если он найден, перед
ним вставляется элемент со значением 9.

Удаление элементов
~~~~~~~~~~~~~~~~~~

Вы можете удалить элементы из вектора, передав соответствующий индекс
или курсор в процедуру удаления :ada:`Delete`. Если мы объединим это с
функциями :ada:`Find_Index` и :ada:`Find` из предыдущего раздела, мы
сможем написать программу, которая ищет определённый элемент и удаляет
его, если он найден:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Remove_Vector_Element

    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Remove_Vector_Element is
       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       V : Vector := 20 & 10 & 0 & 13 & 10 & 13;
       Idx : Extended_Index;
       C   : Cursor;
    begin
       --  С помощью Find_Index получаем индекс
       --  элемента со значением 10
       Idx := V.Find_Index (10);

       --  Проверяем допустимость индекса
       if Idx /= No_Index then
          --  Удаляем элемент вызовом V.Delete
          V.Delete (Idx);
       end if;

       --  С помощью Find получаем курсор
       --  на элемент со значением 13
       C := V.Find (13);

       --  Проверяем допустимость курсора
       if C /= No_Element then
          --  Удаляем элемент вызовом V.Delete
          V.Delete (C);
       end if;

    end Show_Remove_Vector_Element;

Чтобы удалить все элементы с определённым значением, повторяем поиск и
удаление в цикле, пока поиск не вернёт недопустимый индекс или курсор.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Remove_Vector_Elements

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Remove_Vector_Elements is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       use Integer_Vectors;

       procedure Show_Elements (V : Vector) is
       begin
          New_Line;
          Put_Line ("Vector has "
                    & Count_Type'Image (V.Length)
                    & " elements");

          if not V.Is_Empty then
             Put_Line ("Vector elements are: ");
             for E of V loop
                Put_Line ("- " & Integer'Image (E));
             end loop;
          end if;
       end Show_Elements;

       V : Vector := 20 & 10 & 0 & 13 & 10 & 14 & 13;
    begin
       Show_Elements (V);

       --
       --  Удаляем элементы по индексу
       --
       declare
          E : constant Integer := 10;
          I : Extended_Index;
       begin
          New_Line;
          Put_Line
            ("Removing all elements with value of "
             & Integer'Image (E) & "...");
          loop
             I := V.Find_Index (E);
             exit when I = No_Index;
             V.Delete (I);
          end loop;
       end;

       --
       --  Удаляем элементы по курсору
       --
       declare
          E : constant Integer := 13;
          C : Cursor;
       begin
          New_Line;
          Put_Line
            ("Removing all elements with value of "
             & Integer'Image (E) & "...");
          loop
             C := V.Find (E);
             exit when C = No_Element;
             V.Delete (C);
          end loop;
       end;

       Show_Elements (V);
    end Show_Remove_Vector_Elements;

В этом примере мы удаляем из вектора все элементы со значением 10 по индексу,
а все элементы со значением 13 |mdash| по курсору.

Другие операции
~~~~~~~~~~~~~~~

До сих пор мы рассматривали операции с элементами вектора. Теперь перейдём к
операциям с вектором в целом. Самая очевидная из них |mdash| конкатенация
нескольких векторов. Мы также рассмотрим сортировку и слияние отсортированных
векторов. В этих операциях вектор рассматривается как последовательность
элементов, для которых задано отношение порядка.

Конкатенация векторов выполняется с помощью оператора :ada:`&`. Пусть даны два
вектора :ada:`V1` и :ada:`V2`. После выполнения :ada:`V := V1 & V2` вектор
:ada:`V` будет содержать результат их конкатенации.

В пакете :ada:`Ada.Containers.Vectors` есть настраиваемый пакет
:ada:`Generic_Sorting` с операциями сортировки и слияния. Чтобы использовать
эти операции, сначала нужно создать экземпляр пакета. Для векторов целых чисел
из нашего примера следует настроить пакет
:ada:`Integer_Vectors.Generic_Sorting`. В следующем примере показано, как это
сделать.

После настройки :ada:`Generic_Sorting` мы делаем все операции доступными с
помощью спецификатора :ada:`use`. Затем можно вызвать :ada:`Sort`, чтобы
отсортировать вектор, и :ada:`Merge`, чтобы выполнить слияние двух векторов.

В следующем примере мы выполняем конкатенацию, сортировку и слияние, работая с
тремя векторами (:ada:`V1`, :ada:`V2` и :ada:`V3`).

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Vector_Ops

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Vectors;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Vector_Ops is

       package Integer_Vectors is new
         Ada.Containers.Vectors
           (Index_Type   => Natural,
            Element_Type => Integer);

       package Integer_Vectors_Sorting is
         new Integer_Vectors.Generic_Sorting;

       use Integer_Vectors;
       use Integer_Vectors_Sorting;

       procedure Show_Elements (V : Vector) is
       begin
          New_Line;
          Put_Line ("Vector has "
                    & Count_Type'Image (V.Length)
                    & " elements");

          if not V.Is_Empty then
             Put_Line ("Vector elements are: ");
             for E of V loop
                Put_Line ("- " & Integer'Image (E));
             end loop;
          end if;
       end Show_Elements;

       V, V1, V2, V3 : Vector;
    begin
       V1 := 10 & 12 & 18;
       V2 := 11 & 13 & 19;
       V3 := 15 & 19;

       New_Line;
       Put_Line ("---- V1 ----");
       Show_Elements (V1);

       New_Line;
       Put_Line ("---- V2 ----");
       Show_Elements (V2);

       New_Line;
       Put_Line ("---- V3 ----");
       Show_Elements (V3);

       New_Line;
       Put_Line
         ("Concatenating V1, V2 and V3 into V:");

       V := V1 & V2 & V3;

       Show_Elements (V);

       New_Line;
       Put_Line ("Sorting V:");

       Sort (V);

       Show_Elements (V);

       New_Line;
       Put_Line ("Merging V2 into V1:");

       Merge (V1, V2);

       Show_Elements (V1);

    end Show_Vector_Ops;

Согласно Справочному руководству, сложность вызова :ada:`Sort` в худшем случае
должна составлять O(N\ :sup:`2`), а в среднем должна быть лучше, чем
O(N\ :sup:`2`).

Множества
---------

.. raw:: latex

    \setlength{\parskip}{6pt plus 2pt}

Множества |mdash| ещё один вид контейнеров. В векторе элементы могут
повторяться, а в множестве каждый элемент встречается только один раз.

В следующих разделах мы рассмотрим операции над множествами. Многие из них
аналогичны операциям над векторами, поэтому здесь мы опишем их кратко.
Подробности вы найдёте в разделе о векторах.

Инициализация и итерация
~~~~~~~~~~~~~~~~~~~~~~~~

Чтобы инициализировать множество, вы можете вызвать процедуру :ada:`Insert`.
При этом следите за тем, чтобы элементы не повторялись. Попытка вставить
дубликат приведёт к исключению. Если вы не уверены в уникальности элементов,
есть два других варианта.

-  Вариант процедуры :ada:`Insert`, который возвращает логическое значение,
   указывающее, была ли вставка успешной.

-  Процедура :ada:`Include`, при повторной вставке того же значения
   оставляющая множество без изменений.

Для перебора элементов множества, как и в случае с вектором, подходит цикл
:ada:`for E of S`. На каждом шаге вы получаете ссылку на очередной элемент
множества.

Посмотрим на пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Set_Init

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Ordered_Sets;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Set_Init is

       package Integer_Sets is new
         Ada.Containers.Ordered_Sets
           (Element_Type => Integer);

       use Integer_Sets;

       S : Set;
       --  То же, что и S : Integer_Sets.Set;
       C : Cursor;
       Ins : Boolean;
    begin
       S.Insert (20);
       S.Insert (10);
       S.Insert (0);
       S.Insert (13);

       --  Сейчас вызов S.Insert(0) возбудил бы
       --  исключение Constraint_Error, так как
       --  этот элемент уже есть в множестве.
       --  Вызовем вариант Insert, который вместо
       --  исключения возвращает признак успеха
       --  операции (значение типа Boolean).

       S.Insert (0, C, Ins);
       if not Ins then
          Put_Line
            ("Error while inserting 0 into set");
       end if;

       --  Можно также вызвать S.Include.
       --  Если элемент уже есть в множестве,
       --  множество остаётся без изменений.
       S.Include (0);
       S.Include (13);
       S.Include (14);

       Put_Line ("Set has "
                 & Count_Type'Image (S.Length)
                 & " elements");

       --
       --  Перебираем множество в цикле for .. of
       --
       Put_Line ("Elements:");
       for E of S loop
           Put_Line ("- " & Integer'Image (E));
       end loop;
    end Show_Set_Init;

Операции с элементами
~~~~~~~~~~~~~~~~~~~~~

Кратко рассмотрим следующие операции над элементами множества.

-  :ada:`Delete` и :ada:`Exclude` для удаления элементов.

-  :ada:`Contains` и :ada:`Find` для проверки наличия элементов.

Чтобы удалить элемент, вызовите процедуру :ada:`Delete`. Как и описанная выше
процедура :ada:`Insert`, она возбуждает исключение при нарушении условия
операции. Для :ada:`Delete` это происходит, если удаляемого элемента нет в
множестве. Если такая ситуация допустима, вызовите процедуру :ada:`Exclude`.
При отсутствии элемента она оставит множество без изменений.

Функция :ada:`Contains` возвращает значение типа :ada:`Boolean`, указывающее,
содержится ли элемент в множестве. Функция :ada:`Find` также ищет элемент в
множестве, но возвращает курсор на него или :ada:`No_Element`, если элемент не
найден. Для проверки наличия элемента подходит любая из этих функций.

Давайте рассмотрим пример, в котором используются эти операции:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Set_Element_Ops

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Ordered_Sets;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Set_Element_Ops is

       package Integer_Sets is new
         Ada.Containers.Ordered_Sets
           (Element_Type => Integer);

       use Integer_Sets;

       procedure Show_Elements (S : Set) is
       begin
          New_Line;
          Put_Line ("Set has "
                    & Count_Type'Image (S.Length)
                    & " elements");
          Put_Line ("Elements:");
          for E of S loop
             Put_Line ("- " & Integer'Image (E));
          end loop;
       end Show_Elements;

       S : Set;
    begin
       S.Insert (20);
       S.Insert (10);
       S.Insert (0);
       S.Insert (13);

       S.Delete (13);

       --  Повторный вызов S.Delete (13) вызовет
       --  исключение Constraint_Error. Элемента
       --  уже нет в множестве, поэтому удалить
       --  его нельзя. Вместо этого вызовем
       --  S.Exclude:
       S.Exclude (13);

       if S.Contains (20) then
          Put_Line ("Found element 20 in set");
       end if;

       --  Вместо S.Contains можно
       --  также вызвать S.Find
       if S.Find (0) /= No_Element then
          Put_Line ("Found element 0 in set");
       end if;

       Show_Elements (S);
    end Show_Set_Element_Ops;

Помимо упорядоченных множеств, использованных в приведённых выше примерах,
стандартная библиотека предлагает хешированные множества. В таблице приведены
требования Справочного руководства к средней сложности операций.

.. |LOGN_2| replace:: (log N)\ :sup:`2`

+------------------------+-------------------------+---------------------+
| Операции               | :ada:`Ordered_Sets`     | :ada:`Hashed_Sets`  |
+========================+=========================+=====================+
| -  Insert              | O(|LOGN_2|)             | O(log N)            |
| -  Include             | или лучше               |                     |
| -  Replace             |                         |                     |
| -  Delete              |                         |                     |
| -  Exclude             |                         |                     |
| -  Find                |                         |                     |
+------------------------+-------------------------+---------------------+
| Подпрограмма с         | O(1)                    | O(1)                |
| использованием курсора |                         |                     |
+------------------------+-------------------------+---------------------+

Другие операции
~~~~~~~~~~~~~~~

До сих пор мы в основном работали с отдельными элементами множества. В Ada
предусмотрены и обычные операции над множествами |mdash| объединение,
пересечение, разность и симметричная разность. Если для слияния векторов мы
вызывали :ada:`Merge`, то здесь можно использовать привычные операторы,
например :ada:`-`. Соответствие между операциями и операторами показано в
таблице.

+-------------------------+--------------------------------+
| Операции над множеством | Оператор                       |
+=========================+================================+
| Объединение             | :ada:`or`                      |
+-------------------------+--------------------------------+
| Пересечение             | :ada:`and`                     |
+-------------------------+--------------------------------+
| Разность                | :ada:`-`                       |
+-------------------------+--------------------------------+
| Симметричная разность   | :ada:`xor`                     |
+-------------------------+--------------------------------+

В следующем примере используются эти операторы:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Set_Ops

    with Ada.Containers; use Ada.Containers;
    with Ada.Containers.Ordered_Sets;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Set_Ops is

       package Integer_Sets is new
         Ada.Containers.Ordered_Sets
           (Element_Type => Integer);

       use Integer_Sets;

       procedure Show_Elements (S : Set) is
       begin
          Put_Line ("Elements:");
          for E of S loop
             Put_Line ("- " & Integer'Image (E));
          end loop;
       end Show_Elements;

       procedure Show_Op (S       : Set;
                          Op_Name : String) is
       begin
          New_Line;
          Put_Line (Op_Name
                    & "(set #1, set #2) has "
                    & Count_Type'Image (S.Length)
                    & " elements");
       end Show_Op;

       S1, S2, S3 : Set;
    begin
       S1.Insert (0);
       S1.Insert (10);
       S1.Insert (13);

       S2.Insert (0);
       S2.Insert (10);
       S2.Insert (14);

       S3.Insert (0);
       S3.Insert (10);

       New_Line;
       Put_Line ("---- Set #1 ----");
       Show_Elements (S1);

       New_Line;
       Put_Line ("---- Set #2 ----");
       Show_Elements (S2);

       New_Line;
       Put_Line ("---- Set #3 ----");
       Show_Elements (S3);

       New_Line;
       if S3.Is_Subset (S1) then
          Put_Line ("S3 is a subset of S1");
       else
          Put_Line ("S3 is not a subset of S1");
       end if;

       S3 := S1 and S2;
       Show_Op (S3, "Intersection");
       Show_Elements (S3);

       S3 := S1 or S2;
       Show_Op (S3, "Union");
       Show_Elements (S3);

       S3 := S1 - S2;
       Show_Op (S3, "Difference");
       Show_Elements (S3);

       S3 := S1 xor S2;
       Show_Op (S3, "Symmetric difference");
       Show_Elements (S3);

    end Show_Set_Ops;

Отображения для неопределённых типов
------------------------------------

В предыдущих разделах мы рассматривали контейнеры для элементов определённых
типов. В большинстве примеров типом элемента был целочисленный тип
:ada:`Integer`. В контейнерах можно хранить и элементы неопределённых типов,
например :ada:`String`. Для этого предусмотрены специальные разновидности
контейнеров.

Познакомимся ещё с одним классом контейнеров |mdash| отображениями.
Отображение сопоставляет каждому ключу одно значение. Например, если в
качестве ключа взять имя человека, то соответствующим значением может служить
его возраст.

.. raw:: latex

    \newpage

Хешированные отображения
~~~~~~~~~~~~~~~~~~~~~~~~

В хешированных отображениях используется хеш ключа. Его вычисляет функция,
которую вы указываете при настройке пакета.

.. admonition:: В других языках

    Хешированные отображения похожи на словари в Python и хеши в Perl. Одно из
    основных отличий состоит в том, что в этих языках сценариев одно
    отображение может содержать значения разных типов. В Ada тип ключа и тип
    элемента задаются при настройке пакета и остаются неизменными для данного
    отображения. Все ключи должны быть одного типа, а все элементы |mdash|
    одного, возможно другого, типа. Если вам нужно работать с несколькими
    типами, создайте для каждого отдельное отображение.

При настройке пакета :ada:`Ada.Containers.Indefinite_Hashed_Maps` для создания
хешированного отображения мы указываем следующие параметры.

-  :ada:`Key_Type` |mdash| тип ключа.

-  :ada:`Element_Type` |mdash| тип элемента.

-  :ada:`Hash` |mdash| хеш-функция для типа :ada:`Key_Type`.

-  :ada:`Equivalent_Keys` |mdash| оператор равенства (например, :ada:`=`),
   определяющий, следует ли считать два ключа равными.

   -  Если для типа :ada:`Key_Type` определён стандартный оператор
      равенства, его можно передать в качестве :ada:`Equivalent_Keys`.

В следующем примере ключом служит строка. Мы используем функцию :ada:`Hash`,
которую стандартная библиотека предоставляет для строк
(:ada:`Ada.Strings.Hash`), и стандартный оператор равенства.

Чтобы добавить элемент в хешированное отображение, вызовите :ada:`Insert`.
Если элемент уже содержится в отображении :ada:`M`, к нему можно обратиться
непосредственно по ключу. Например, чтобы изменить значение элемента,
достаточно написать :ada:`M ("My_Key") := 10`. Если ключ не найден,
возбуждается исключение. Для проверки наличия ключа служит функция
:ada:`Contains`, знакомая нам по разделу о множествах.

Посмотрим на пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Hashed_Map

    with Ada.Containers.Indefinite_Hashed_Maps;
    with Ada.Strings.Hash;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Hashed_Map is

       package Integer_Hashed_Maps is new
         Ada.Containers.Indefinite_Hashed_Maps
           (Key_Type        => String,
            Element_Type    => Integer,
            Hash            => Ada.Strings.Hash,
            Equivalent_Keys => "=");

       use Integer_Hashed_Maps;

       M : Map;
       --  Равносильное объявление:
       --
       --  M : Integer_Hashed_Maps.Map;
    begin
       M.Include ("Alice", 24);
       M.Include ("John",  40);
       M.Include ("Bob",   28);

       if M.Contains ("Alice") then
          Put_Line ("Alice's age is "
                    & Integer'Image (M ("Alice")));
       end if;

       --  Обновляем возраст Алисы.
       --  Ключ уже должен быть в M.
       --  Иначе возникнет исключение.
       M ("Alice") := 25;

       New_Line; Put_Line ("Name & Age:");
       for C in M.Iterate loop
          Put_Line (Key (C) & ": "
                    & Integer'Image (M (C)));
       end loop;

    end Show_Hashed_Map;

Упорядоченные отображения
~~~~~~~~~~~~~~~~~~~~~~~~~

Упорядоченные отображения имеют много общего с хешированными. Рассмотрим
основные отличия.

-  Вместо хеш-функции нужно указать функцию сравнения (оператор :ada:`<`). С
   её помощью отображение упорядочивает элементы по ключу, что позволяет
   применять двоичный поиск со сложностью O(log N).

   -  Если для типа :ada:`Key_Type` определён стандартный оператор
      :ada:`<`, его можно использовать так же, как мы использовали
      :ada:`Equivalent_Keys` для хешированных отображений.

Давайте посмотрим на пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Containers.Show_Ordered_Map

    with Ada.Containers.Indefinite_Ordered_Maps;

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Ordered_Map is

       package Integer_Ordered_Maps is new
         Ada.Containers.Indefinite_Ordered_Maps
           (Key_Type        => String,
            Element_Type    => Integer);

       use Integer_Ordered_Maps;

       M : Map;
    begin
       M.Include ("Alice", 24);
       M.Include ("John",  40);
       M.Include ("Bob",   28);

       if M.Contains ("Alice") then
          Put_Line ("Alice's age is "
                    & Integer'Image (M ("Alice")));
       end if;

       --  Обновляем возраст Алисы.
       --  Ключ уже должен быть в M.
       M ("Alice") := 25;

       New_Line; Put_Line ("Name & Age:");
       for C in M.Iterate loop
          Put_Line (Key (C) & ": "
                    & Integer'Image (M (C)));
       end loop;

    end Show_Ordered_Map;

Обратите внимание, как похожи этот пример и пример из предыдущего раздела. У
обоих видов отображений много общих операций, поэтому для перехода от
хешированного отображения к упорядоченному потребовалось совсем немного
изменений. Основное различие заметно при запуске программ. При обходе
хешированного отображения элементы обычно выводятся в произвольном порядке, а
при обходе упорядоченного |mdash| всегда в порядке ключей.

Сложность
~~~~~~~~~

Когда нужно сопоставить ключам значения другого типа и быстро находить их по
ключу, хешированные отображения обычно оказываются самой быстрой из доступных
в Ada структур данных. В большинстве случаев они немного быстрее упорядоченных
отображений. Поэтому, если порядок не важен, используйте хешированные
отображения.

Справочное руководство требует следующей средней сложности операций:

+------------------------+-------------------------+---------------------+
| Операции               | :ada:`Ordered_Maps`     | :ada:`Hashed_Maps`  |
+========================+=========================+=====================+
| -  Insert              | O(|LOGN_2|) или лучше   | O(log N)            |
| -  Include             |                         |                     |
| -  Replace             |                         |                     |
| -  Delete              |                         |                     |
| -  Exclude             |                         |                     |
| -  Find                |                         |                     |
+------------------------+-------------------------+---------------------+
| Подпрограмма с         | O(1)                    | O(1)                |
| использованием курсора |                         |                     |
+------------------------+-------------------------+---------------------+
