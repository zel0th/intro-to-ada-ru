Объектно-ориентированное программирование
=========================================

.. role:: ada(code)
   :language: ada

.. role:: c(code)
   :language: c

.. role:: cpp(code)
   :language: c++

.. raw:: latex

    \setlength{\parskip}{4.0pt plus 1pt minus .5pt}

Объектно-ориентированное программирование (ООП) — широкое понятие, которому
трудно дать точное определение. Разработчики разных языков программирования
часто по-своему понимают ООП. Отсюда и сходства, и различия между
реализациями.

Одна из моделей всё же «победила» в споре о том, что считать
объектно-ориентированным подходом, хотя бы по популярности. Эта модель
используется в языке Java и во многом напоминает модель C++. Перечислим её
основные черты.

-  Производные типы и расширение типов. Большинство объектно-ориентированных
   языков позволяют добавлять новые поля в производные типы.

-  Заменяемость подтипов. В некоторых случаях объекты производного типа могут
   использоваться вместо объектов базового типа.

-  Полиморфизм времени выполнения. Вызов связанной с типом объекта
   подпрограммы, обычно называемой *методом*, может диспетчеризироваться во
   время выполнения программы в зависимости от конкретного типа объекта.

-  Инкапсуляция. Объекты могут скрывать часть своих данных.

-  Расширяемость. За пределами вашего пакета и даже всей библиотеки другие
   программисты могут создавать производные от ваших типов и определять для
   них собственное поведение.

Язык Ada появился задолго до того, как объектно-ориентированное
программирование стало столь популярным. Некоторые из перечисленных механизмов
были уже в самой первой версии Ada, ещё до появления в языке того, что принято
называть поддержкой ООП.

-  Как мы видели, границы инкапсуляции в Ada проходят на уровне пакета, а не
   отдельного типа.

-  Заменяемость обеспечивают подтипы. Правила статической проверки допускают
   свободную подстановку объектов одного подтипа вместо объектов другого
   подтипа того же типа. Если при этом нарушено динамическое ограничение
   подтипа, ошибка обнаружится во время выполнения.

-  Полиморфизм времени выполнения можно реализовать с помощью записей с
   вариантами.

Однако, если не считать записей с вариантами, в этом списке недостаёт
расширения типов и расширяемости.

В редакции Ada 1995 года этот пробел восполнили *теговые типы*. Они
существенно упростили программирование в объектно-ориентированном стиле.

.. note::
    Вполне реально написать программу на Ada, не создав ни одного тегового
    типа. Как и многие другие средства Ada, их необязательно применять,
    если вы предпочитаете другой стиль или они вам просто не нужны.

    Тем не менее для некоторых задач теговые типы лучше всего выражают суть
    решения. Возможно, это как раз ваш случай. Тогда читайте дальше!

Производные типы
----------------

Прежде чем перейти к теговым типам, вернёмся к теме, которой мы уже касались,
но пока не рассматривали подробно.

На основе любого типа Ada можно создать один или несколько новых типов.
Механизм создания производных типов встроен в язык.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Newtypes

    package Newtypes is
       type Point is record
          X, Y : Integer;
       end record;

       type New_Point is new Point;
    end Newtypes;

Создание производных типов помогает обеспечить строгую типизацию, поскольку
система типов рассматривает эти два типа как несовместимые.

Но этим дело не ограничивается. Создавая производный тип, вы наследуете
представление данных родительского типа и можете унаследовать его поведение.

В частности, производный тип наследует так называемые *примитивные операции*.
Примитивная операция (или просто *примитив*) — это подпрограмма, связанная с
типом. В Ada такие подпрограммы объявляются в той же области видимости, что и
сам тип.

.. attention::
    В рассматриваемом случае подпрограмма станет примитивом типа только
    при соблюдении двух условий.

    1. Подпрограмма объявлена в той же области видимости, что и тип.
    2. Тип и подпрограмма объявлены в пакете.

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Primitives

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Primitives is
       package Week is
          type Days is (Monday, Tuesday, Wednesday,
                        Thursday, Friday,
                        Saturday, Sunday);

          --  Print_Day — примитивная
          --  операция типа Days
         procedure Print_Day (D : Days);
       end Week;

       package body Week is
          procedure Print_Day (D : Days) is
          begin
             Put_Line (Days'Image (D));
          end Print_Day;
       end Week;

       use Week;
       type Weekend_Days is new
         Days range Saturday .. Sunday;

       --  Процедура Print_Day наследуется
       --  автоматически, как если бы здесь
       --
       --  procedure Print_Day (D : Weekend_Days);
       --
       --  объявили с тем же телом.

       Sat : Weekend_Days := Saturday;
    begin
       Print_Day (Sat);
    end Primitives;

Этот вид наследования полезен не только для записей. Как видно из примера, его
можно применять и для дискретных типов. Однако сходство с
объектно-ориентированным наследованием лишь внешнее.

-  Сам по себе этот механизм не позволяет расширять записи. По умолчанию
   производный тип наследует представление базового типа. (*Прим. пер.*
   В оригинале сказано, что представления **всегда** совпадают. На практике
   для производного типа можно явно задать другое представление данных.)

-  Этот механизм не обеспечивает динамической диспетчеризации и полиморфизма.
   Тип объекта фиксирован и известен статически.

Есть и другие различия, но перечислять их все здесь нет смысла. Достаточно
запомнить, что такая форма наследования подходит, если вам нужно статически
унаследовать поведение, не дублируя код и не прибегая к композиции. Если нужны
динамические возможности, обычно связанные с ООП, потребуется другой механизм.

Теговые типы
------------

В редакции языка Ada 1995 года появились теговые типы. Они дали единый
механизм для программирования в объектно-ориентированном стиле, описанном в
начале главы.

Теговые типы очень похожи на обычные записи, но у них есть несколько
дополнительных свойств.

-  В каждом объекте хранится *тег*, по которому определяется
   :wikipedia:`тип объекта во время выполнения <Run-time_type_information>`.

-  Для примитивов возможна диспетчеризация. Примитив тегового типа — это то,
   что в Java или C++ называют *методом*. Если создать производный тип и
   переопределить в нём примитив базового типа, то при диспетчеризируемом
   вызове выбор реализации будет зависеть от фактического типа объекта во
   время выполнения.

-  Специальные правила заменяемости позволяют использовать объекты
   производного тегового типа там, где по правилам статической проверки
   ожидается объект базового типа.

Рассмотрим первые объявления теговых типов:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types

    package P is
       type My_Class is tagged null record;
       --  Обычная запись с дополнительным
       --  ключевым словом tagged

       --  Методы объявляются за пределами
       --  определения типа:

       procedure Foo (Self : in out My_Class);
       --  Процедура с параметром типа
       --  My_Class, объявленная в том же
       --  пакете, будет методом.

       --  Так наследуют теговый тип:

       type Derived is new My_Class with record
          A : Integer;
          --  Можно добавлять новые поля.
       end record;

       overriding
       procedure Foo (Self : in out Derived);
       --  Слово overriding необязательно,
       --  но компилятор проверяет его смысл.
    end P;

    with Ada.Text_IO; use Ada.Text_IO;

    package body P is
       procedure Foo (Self : in out My_Class) is
       begin
          Put_Line ("In My_Class.Foo");
       end Foo;

       procedure Foo (Self : in out Derived) is
       begin
          Put_Line ("In Derived.Foo, A = "
                    & Integer'Image (Self.A));
       end Foo;
    end P;

Надклассовые типы
-----------------

Чтобы сохранить согласованность с остальными средствами языка, потребовалось
особое обозначение для следующего случая. Объект принадлежит данному теговому
типу или любому из его потомков.

В Ada для этого служит *надклассовый тип*. В ООП он понадобится, как только
речь зайдёт о полиморфизме. Например, следующая программа не скомпилируется:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types
    :class: ada-expect-compile-error

    with P; use P;

    procedure Main is

       O1 : My_Class;
       --  Объявляем объект типа My_Class

       O2 : Derived := (A => 12);
       --  Объявляем объект типа Derived

       O3 : My_Class := O2;
       --  ОШИБКА: пытаемся присвоить
       --  значение типа Derived переменной
       --  типа My_Class.
    begin
       null;
    end Main;

Причина в том, что объект типа :ada:`T` имеет в точности тип :ada:`T`
независимо от того, теговый этот тип или нет. А нам нужно, чтобы :ada:`O3` мог
содержать объект типа :ada:`My_Class` или любого типа, производного от
:ada:`My_Class`. Вот как это записать:

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types

    with P; use P;

    procedure Main is
       O1 : My_Class;
       --  Объявляем объект типа My_Class

       O2 : Derived := (A => 12);
       --  Объявляем объект типа Derived

       O3 : My_Class'Class := O2;
       --  Верно: My_Class'Class обозначает
       --  надклассовый тип для My_Class.
       --  Он охватывает все типы,
       --  производные от My_Class,
       --  и сам тип My_Class.
    begin
       null;
    end Main;

.. attention::
    Размер объекта надклассового типа заранее неизвестен, поскольку он
    может совпадать с размером объекта любого из типов-потомков. Поэтому
    надклассовый тип является неопределённым со всеми вытекающими из
    этого ограничениями.

    -  Его нельзя использовать в качестве типа компоненты записи.

    -  Объект надклассового типа нужно инициализировать при объявлении. Для
       такого объекта задать ограничение иным способом нельзя.

Операции диспетчеризации
------------------------

В производном теговом типе разрешено переопределять операции. При
диспетчеризируемом вызове фактический тип объекта определяет, какой
примитив (метод) будет вызван.

Переменная типа :ada:`My_Class` хранит только объекты этого типа.
Для диспетчеризации нужен надклассовый тип :ada:`My_Class'Class`.
Он охватывает как сам :ada:`My_Class`, так и всех его потомков.

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types

    with P; use P;

    procedure Main is
       O1 : My_Class;
       --  Объявляем объект типа My_Class

       O2 : Derived := (A => 12);
       --  Объявляем объект типа Derived

       O3 : My_Class'Class := O2;

       O4 : My_Class'Class := O1;
    begin
       Foo (O1);
       --  Прямой вызов My_Class.Foo
       Foo (O2);
       --  Прямой вызов Derived.Foo
       Foo (O3);
       --  Диспетчеризация: Derived.Foo
       Foo (O4);
       --  Диспетчеризация: My_Class.Foo
    end Main;

.. admonition:: Внимание

    Чтобы вызвать родительский метод, объект типа :ada:`Derived` приводят
    к типу :ada:`My_Class`. В Ada это *преобразование представления*.

    Теговые объекты передаются по ссылке. Если подпрограмма изменит такое
    представление, изменится и сам объект. (*Прим. пер.* В примере ниже
    создаётся отдельный объект :ada:`O2` с тегом :ada:`My_Class`. Изменения
    в :ada:`O2` не затрагивают :ada:`O1`.)

    .. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types

        with P; use P;

        procedure Main is
           O1 : Derived := (A => 12);
           --  Объявляем объект типа Derived

           O2 : My_Class := My_Class (O1);

           O3 : My_Class'Class := O2;
        begin
           Foo (O1);
           --  Прямой вызов Derived.Foo
           Foo (O2);
           --  Прямой вызов My_Class.Foo

           Foo (O3);
           --  Диспетчеризация: My_Class.Foo
        end Main;

Точечная нотация
----------------

Примитивы теговых типов можно вызывать с помощью нотации, более привычной для
тех, кто программирует в объектно-ориентированном стиле. Например, вызовы
примитива :ada:`Foo` в предыдущей программе можно записать и так:

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types

    with P; use P;

    procedure Main is
       O1 : My_Class;
       --  Объявляем объект типа My_Class

       O2 : Derived := (A => 12);
       --  Объявляем объект типа Derived

       O3 : My_Class'Class := O2;

       O4 : My_Class'Class := O1;
    begin
       O1.Foo;
       --  Прямой вызов My_Class.Foo
       O2.Foo;
       --  Прямой вызов Derived.Foo
       O3.Foo;
       --  Диспетчеризация: Derived.Foo
       O4.Foo;
       --  Диспетчеризация: My_Class.Foo
    end Main;

Если параметр, по которому выполняется диспетчеризация, стоит первым, как в
наших примерах, примитив можно вызвать с помощью точечной нотации. Все
остальные параметры передаются обычным образом:

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Types

    with P; use P;

    procedure Main is
       package Extend is
          type D2 is new Derived with null record;

          procedure Bar (Self : in out D2;
                         Val  :        Integer);
       end Extend;

       package body Extend is
          procedure Bar (Self : in out D2;
                         Val  :        Integer) is
          begin
             Self.A := Self.A + Val;
          end Bar;
       end Extend;

       use Extend;

       Obj : D2 := (A => 15);
    begin
       Obj.Bar (2);
       Obj.Foo;
    end Main;

Личные и лимитируемые типы с тегами
-----------------------------------

В главе :doc:`./privacy` мы видели, что типы могут быть объявлены
лимитируемыми или личными. В этом разделе мы увидим, как применить эти методы
инкапсуляции к теговым типам.

Это пример личного тегового типа:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Private_Types

    package P is
       type T is tagged private;
    private
       type T is tagged record
          E : Integer;
       end record;
    end P;

Это пример лимитируемого тегового типа:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Limited_Types

    package P is
       type T is tagged limited record
          E : Integer;
       end record;
    end P;

Свойства *лимитируемого* и *личного* типов можно объединить и объявить
лимитируемый личный теговый тип:

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Tagged_Limited_Private_Types

    package P is
       type T is tagged limited private;

       procedure Init (A : in out T);
    private
       type T is tagged limited record
          E : Integer;
       end record;
    end P;

    package body P is

       procedure Init (A : in out T) is
       begin
          A.E := 0;
       end Init;

    end P;

    with P; use P;

    procedure Main is
       T1, T2 : T;
    begin
       T1.Init;
       T2.Init;

       --  Эта строка вызовет ошибку,
       --  так как T — личный тип:
       --
       --  T1.E := 0;

       --  Эта строка вызовет ошибку,
       --  так как T — лимитируемый тип:
       --
       --  T2 := T1;
    end Main;

В процедуре :ada:`Main` закомментированы два оператора присваивания. Если
убрать комментарии, компилятор обнаружит две ошибки, поскольку тип :ada:`T`
является лимитируемым и личным.

-  Нельзя присвоить значение непосредственно компоненте :ada:`T1.E`, поскольку
   тип :ada:`T` личный.

-  Нельзя присвоить значение :ada:`T1` переменной :ada:`T2`, поскольку тип
   :ada:`T` лимитируемый.

В этом отношении теговые и нетеговые типы ничем не отличаются. Для нетеговых
типов возникли бы те же ошибки компиляции.

Надклассовые ссылочные типы
---------------------------

Рассмотрим применение надклассовых ссылочных типов в Ada. Объявим
теговый тип :ada:`T` и производный от него тип :ada:`T_New`.

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Classwide_Error

    package P is
       type T is tagged null record;

       procedure Show (Dummy : T);

       type T_New is new T with null record;

       procedure Show (Dummy : T_New);
    end P;

    with Ada.Text_IO; use Ada.Text_IO;

    package body P is

       procedure Show (Dummy : T) is
       begin
          Put_Line ("Using type "
                    & T'External_Tag);
       end Show;

       procedure Show (Dummy : T_New) is
       begin
          Put_Line ("Using type "
                    & T_New'External_Tag);
       end Show;

    end P;

Для демонстрации диспетчеризации достаточно даже пустых записей
:ada:`T` и :ada:`T_New`. В процедуре :ada:`Show` атрибут :ada:`'External_Tag`
возвращает строку с именем тегового типа.

Для диспетчеризации нужен объект надклассового типа, в нашем случае
:ada:`T'Class`.

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Classwide_Error

    with P; use P;

    procedure Dispatching_Example is
       T2         :          T_New;
       T_Dispatch : constant T'Class := T2;
    begin
       T_Dispatch.Show;
    end Dispatching_Example;

Теперь вызовем :ada:`Show` в цикле для каждого элемента массива
:ada:`T_Arr`. Выбор процедуры зависит от фактического типа объекта.

.. code-block:: ada

    for I in T_Arr'Range loop
       T_Arr (I).Show;
       --  Выбираем Show по фактическому
       --  типу объекта T_Arr (I)
    end loop;

Однако непосредственно объявить массив с элементами :ada:`T'Class` невозможно:

.. code:: ada compile_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Classwide_Error
    :class: ada-expect-compile-error

    with P; use P;

    procedure Classwide_Compilation_Error is
       T_Arr  : array (1 .. 2) of T'Class;
       --                         ^
       --               Ошибка компиляции!
    begin
       for I in T_Arr'Range loop
          T_Arr (I).Show;
       end loop;
    end Classwide_Compilation_Error;

Компилятору неизвестен тип каждого элемента. Выделим память под объекты
разных типов динамически, а в массиве :ada:`T_Arr` сохраним ссылки на них.
Для этого объявим надклассовый ссылочный тип.

.. code-block:: ada

    type T_Class is access T'Class;

В примере с :ada:`T_Class` выбор процедуры зависит от типа, указанного
при выделении памяти. Добавим процедуру :ada:`Init`, которую тип
:ada:`T_New` наследует без переопределения.

.. code:: ada run_button project=Courses.Intro_To_Ada.Object_Oriented_Programming.Classwide_Access

    package P is
       type T is tagged record
          E : Integer;
       end record;

       type T_Class is access T'Class;

       procedure Init (A : in out T);

       procedure Show (Dummy : T);

       type T_New is new T with null record;

       procedure Show (Dummy : T_New);

    end P;

    with Ada.Text_IO; use Ada.Text_IO;

    package body P is

       procedure Init (A : in out T) is
       begin
          Put_Line ("Initializing type T...");
          A.E := 0;
       end Init;

       procedure Show (Dummy : T) is
       begin
          Put_Line ("Using type "
                    & T'External_Tag);
       end Show;

       procedure Show (Dummy : T_New) is
       begin
          Put_Line ("Using type "
                    & T_New'External_Tag);
       end Show;

    end P;

    with Ada.Text_IO; use Ada.Text_IO;
    with P;           use P;

    procedure Main is
       T_Arr  : array (1 .. 2) of T_Class;
    begin
       T_Arr (1) := new T;
       T_Arr (2) := new T_New;

       for I in T_Arr'Range loop
          Put_Line ("Element # "
                    & Integer'Image (I));

          T_Arr (I).Init;
          T_Arr (I).Show;

          Put_Line ("-----------");
       end loop;
    end Main;

Элемент :ada:`T_Arr (1)` ссылается на объект типа :ada:`T`, второй элемент
ссылается на объект типа :ada:`T_New`. Для обоих вызывается :ada:`Init` типа
:ada:`T`, а реализацию :ada:`Show` определяет фактический тип объекта.

.. raw:: latex

    \setlength{\parskip}{6pt plus 2pt}
