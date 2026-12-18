Контрактное проектирование
==========================

.. include:: ../../../global.txt

В программировании контракты позволяют явно сформулировать ожидания.
Простейший пример контракта дают режимы параметров подпрограммы. Если в
спецификации подпрограммы :ada:`Op` для параметра указан режим :ada:`in`, то
вызывающая сторона знает, что :ada:`Op` не изменит переданный аргумент.
Подпрограмма лишь прочтёт содержащуюся в нём информацию. Другие примеры
контрактов дают ограничения и подтипы. Такие спецификации помогают
согласовать работу разных частей приложения.

В основе *контрактного программирования* лежат пред- и постусловия, предикаты
подтипов и инварианты типов. Рассмотрим их в этой главе.

Пред- и постусловия
-------------------

Пред- и постусловия задают требования к входным и выходным параметрам
подпрограмм и к значениям, возвращаемым функциями. Требования, которые должны
выполняться перед вызовом подпрограммы :ada:`Op`, называются предусловиями.
Требования, которые должны выполняться после её нормального завершения,
называются постусловиями. Их удобно представлять как взаимные обязательства.
За выполнение предусловия отвечает вызывающая сторона, за выполнение
постусловия отвечает сама подпрограмма.

Пред- и постусловия задаются в объявлении подпрограммы с помощью спецификаций
аспектов. Спецификация :ada:`with Pre => <условие>` задаёт предусловие, а
:ada:`with Post => <условие>` задаёт постусловие.

Рассмотрим пример предусловия:

.. code:: ada run_button project=Courses.Intro_To_Ada.Contracts.Show_Simple_Precondition
    :class: ada-run-expect-failure

    procedure Show_Simple_Precondition is

       procedure DB_Entry (Name : String;
                           Age  : Natural)
         with Pre => Name'Length > 0
       is
       begin
          --  Реализация пропущена
          null;
       end DB_Entry;
    begin
       DB_Entry ("John", 30);

       --  Предусловие нарушено!
       DB_Entry ("",     21);
    end Show_Simple_Precondition;

В этом примере поле имени в базе данных не должно содержать пустую строку. Мы
задаём это требование в виде предусловия. Длина строки, переданной в качестве
параметра :ada:`Name` процедуры :ada:`DB_Entry`, должна быть больше нуля.
Если передать в :ada:`DB_Entry` пустую строку, проверка предусловия
завершится ошибкой.

.. admonition:: В инструментарии GNAT

    Для проверки пред- и постусловий GNAT генерирует код, который проверяет
    утверждения во время выполнения программы. По умолчанию проверка
    утверждений отключена. Чтобы включить её, укажите при компиляции ключ
    ``-gnata``.

Прежде чем перейти к следующему примеру, кратко обсудим кванторные выражения.
С их помощью удобно записывать пред- и постусловия. Кванторное выражение
возвращает логическое значение, которое показывает, удовлетворяют ли элементы
массива или контейнера заданному условию. В выражении
:ada:`(for all I in A'Range => <условие для A(I)>)` буква :ada:`A` обозначает
массив, а :ada:`I` обозначает индекс. Квантор :ada:`for all` проверяет,
выполняется ли условие для каждого элемента. Например:

.. code-block:: ada
    :class: ada-nocheck

    (for all I in A'Range => A (I) = 0)

Это кванторное выражение истинно только тогда, когда все элементы массива
:ada:`A` равны нулю.

Другой вид кванторного выражения использует :ada:`for some` и выглядит
сходным образом: :ada:`(for some I in A'Range => <условие для A(I)>)`. Здесь
проверяется, выполняется ли условие *хотя бы для одного* элемента.

Проиллюстрируем постусловия на следующем примере:

.. code:: ada run_button project=Courses.Intro_To_Ada.Contracts.Show_Simple_Postcondition

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Postcondition is

       type Int_8 is range -2 ** 7 .. 2 ** 7 - 1;

       type Int_8_Array is
         array (Integer range <>) of Int_8;

       function Square (A : Int_8) return Int_8 is
         (A * A)
           with Post => (if abs A in 0 | 1
                         then Square'Result = abs A
                         else Square'Result > A);

       procedure Square (A : in out Int_8_Array)
         with Post => (for all I in A'Range =>
                         A (I) = A'Old (I) *
                                 A'Old (I))
       is
       begin
          for V of A loop
             V := Square (V);
          end loop;
       end Square;

       V : Int_8_Array := (-2, -1, 0, 1, 10, 11);
    begin
       for E of V loop
          Put_Line ("Original: "
                    & Int_8'Image (E));
       end loop;
       New_Line;

       Square (V);
       for E of V loop
          Put_Line ("Square:   "
                    & Int_8'Image (E));
       end loop;
    end Show_Simple_Postcondition;

Мы объявляем восьмибитный целочисленный тип со знаком :ada:`Int_8` и тип
массива таких чисел :ada:`Int_8_Array`. Мы хотим убедиться, что после вызова
процедуры :ada:`Square` каждый элемент массива равен квадрату своего
исходного значения. Для этого в постусловии мы используем выражение с
квантором :ada:`for all`. Атрибут :ada:`'Old` позволяет обратиться к значению
параметра до вызова процедуры.

Для функции :ada:`Square` с параметром типа :ada:`Int_8` мы также хотим
проверить, что результат больше аргумента. Исключение составляют числа −1, 0
и 1, для которых результат равен модулю аргумента. Чтобы сравнить результат
функции с входным значением, в постусловии мы применяем атрибут
:ada:`'Result` к имени функции.

В объявлении одной подпрограммы можно задать и предусловие, и постусловие.
Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Contracts.Show_Simple_Contract
    :class: ada-run-expect-failure

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Simple_Contract is

       type Int_8 is range -2 ** 7 .. 2 ** 7 - 1;

       function Square (A : Int_8) return Int_8 is
         (A * A)
           with
             Pre  => (Integer'Size >= Int_8'Size * 2
                      and Integer (A) *
                            Integer (A) <=
                          Integer (Int_8'Last)),
             Post => (if abs A in 0 | 1
                      then Square'Result = abs A
                      else Square'Result > A);

       V : Int_8;
    begin
       V := Square (11);
       Put_Line ("Square of 11 is "
                 & Int_8'Image (V));

       --  Предусловие нарушено...
       V := Square (12);
       Put_Line ("Square of 12 is "
                 & Int_8'Image (V));
    end Show_Simple_Contract;

В этом примере предусловие защищает функцию :ada:`Square` от переполнения при
возведении числа типа :ada:`Int_8` в квадрат. Для промежуточных вычислений мы
преобразуем аргумент в тип :ada:`Integer`. Проверяем, что этот тип достаточно
широк, а квадрат аргумента не превышает :ada:`Int_8'Last`. Постусловие
осталось таким же, как в предыдущем примере.

Предикаты
---------

Предикаты задают требования к типам. По смыслу они близки к пред- и
постусловиям подпрограмм. Проверяя условие для каждого объекта типа :ada:`T`,
мы убеждаемся, что объект удовлетворяет требованиям своего типа.

Различают статические и динамические предикаты. Если говорить упрощённо,
статические предикаты позволяют проверять значения ещё при компиляции, а
динамические проверяются во время выполнения программы. Обычно статические
предикаты используют для скалярных типов, а динамические для более сложных.

Статические и динамические предикаты указываются с помощью следующих
спецификаций:

-  :ada:`with Static_Predicate => <свойство>`

-  :ada:`with Dynamic_Predicate => <свойство>`

Рассмотрим пример динамического предиката:

.. code:: ada run_button project=Courses.Intro_To_Ada.Contracts.Show_Dynamic_Predicate_Courses
    :class: ada-run-expect-failure

    with Ada.Calendar; use Ada.Calendar;

    with Ada.Containers.Vectors;

    with Ada.Strings.Unbounded;
    use  Ada.Strings.Unbounded;

    procedure Show_Dynamic_Predicate_Courses is

       package Courses is
          type Course_Container is private;

          type Course is record
             Name       : Unbounded_String;
             Start_Date : Time;
             End_Date   : Time;
          end record
            with Dynamic_Predicate =>
              Course.Start_Date <= Course.End_Date;

          procedure Add (CC : in out Course_Container;
                         C  :        Course);
       private
          package Course_Vectors is new
            Ada.Containers.Vectors
              (Index_Type   => Natural,
               Element_Type => Course);

          type Course_Container is record
             V : Course_Vectors.Vector;
          end record;
       end Courses;

       package body Courses is
          procedure Add (CC : in out Course_Container;
                         C  :        Course) is
          begin
             CC.V.Append (C);
          end Add;
       end Courses;

       use Courses;

       CC : Course_Container;
    begin
       Add (CC,
            Course'(
              Name       =>
                To_Unbounded_String
                  ("Intro to Photography"),
              Start_Date =>
                Time_Of (2018, 5, 1),
              End_Date   =>
                Time_Of (2018, 5, 10)));

       --  Здесь ожидается ошибка при проверке
       --  динамического предиката
       Add (CC,
            Course'(
              Name       =>
                To_Unbounded_String
                  ("Intro to Video Recording"),
              Start_Date =>
                Time_Of (2019, 5, 1),
              End_Date   =>
                Time_Of (2018, 5, 10)));

    end Show_Dynamic_Predicate_Courses;

В этом примере пакет :ada:`Courses` определяет тип :ada:`Course` и тип
:ada:`Course_Container`, объект которого содержит все курсы. Для каждого
курса дата начала должна быть не позже даты окончания. Мы задаём это правило
в виде динамического предиката для типа :ada:`Course`. Предикат проверяется
для каждого объекта. Там, где обычно указывается переменная, в выражении
предиката стоит имя типа. Оно обозначает проверяемый в данный момент объект.

В приведённом примере используются неограниченные строки и даты. Оба типа
входят в стандартную библиотеку Ada. Подробнее о них рассказано в следующих
разделах:

-  :ref:`Неограниченные строки <Intro_Ada_Unbounded_Strings>` (тип
   :ada:`Unbounded_String`)

-  :ref:`Обработка даты и времени <Intro_Ada_Dates_Times>`.

Статические предикаты, как уже упоминалось, обычно применяются к скалярным
типам и допускают проверку во время компиляции. Они особенно полезны для
выбора несмежных значений перечислимого типа. Классический пример даёт
перечисление дней недели:

.. code-block:: ada

    type Week is (Mon, Tue, Wed, Thu, Fri, Sat, Sun);

Чтобы выделить рабочие дни недели, достаточно объявить подтип
(:ada:`subtype`) с диапазоном значений типа :ada:`Week`. Например:

.. code-block:: ada

    subtype Work_Week is Week range Mon .. Fri;

Диапазон в Ada всегда непрерывен. С его помощью нельзя выбрать только первый,
средний и последний дни рабочей недели. Для этого воспользуемся статическим
предикатом:

.. code-block:: ada

   subtype Check_Days is Work_Week
     with Static_Predicate =>
            Check_Days in Mon | Wed | Fri;

Давайте посмотрим на полный пример:

.. code:: ada run_button project=Courses.Intro_To_Ada.Contracts.Show_Predicates
    :class: ada-run-expect-failure

    with Ada.Text_IO; use Ada.Text_IO;

    procedure Show_Predicates is

       type Week is (Mon, Tue, Wed, Thu,
                     Fri, Sat, Sun);

       subtype Work_Week is Week range Mon .. Fri;

       subtype Test_Days is Work_Week
         with Static_Predicate =>
           Test_Days in Mon | Wed | Fri;

       type Tests_Week is array (Week) of Natural
         with Dynamic_Predicate =>
           (for all I in Tests_Week'Range =>
              (case I is
                   when Test_Days =>
                      Tests_Week (I) > 0,
                   when others    =>
                      Tests_Week (I) = 0));

       Num_Tests : Tests_Week :=
                     (Mon => 3, Tue => 0,
                      Wed => 4, Thu => 0,
                      Fri => 2, Sat => 0,
                      Sun => 0);

       procedure Display_Tests (N : Tests_Week) is
       begin
          for I in Test_Days loop
             Put_Line ("# tests on "
                       & Test_Days'Image (I)
                       & " => "
                       & Integer'Image (N (I)));
          end loop;
       end Display_Tests;

    begin
       Display_Tests (Num_Tests);

       --  При записи недопустимого значения
       --  в отдельный элемент массива
       --  типа Tests_Week предикат
       --  не проверяется.
       Num_Tests (Tue) := 2;

       --  При присваивании всему массиву
       --  типа Tests_Week предикат проверяется.
       --  Например:
       --
       --  Num_Tests := (others => 0);

       --  Вызов подпрограммы с параметром
       --  типа Tests_Week тоже приводит
       --  к проверке предиката. Поэтому
       --  следующая строка вызовет ошибку.
       Display_Tests (Num_Tests);
    end Show_Predicates;

Программа ведёт учёт числа тестов, проводимых в каждый день недели. Тесты
должны проходить только в три рабочих дня, указанных в подтипе
:ada:`Test_Days`. Мы объявляем тип массива :ada:`Tests_Week`, в котором
каждому дню недели соответствует число тестов. Динамический предикат этого
типа требует, чтобы в каждый из трёх выбранных дней проходил хотя бы один
тест, а в остальные дни тестов не было. Фактическое число тестов по дням
хранится в массиве :ada:`Num_Tests` типа :ada:`Tests_Week`.

При инициализации :ada:`Num_Tests` проверяется динамический предикат типа
:ada:`Tests_Week`. Если начальное значение недопустимо, проверка завершится
ошибкой. Однако присваивание значения отдельному элементу массива не приводит
к проверке предиката. Дело в том, что для заполнения сложной структуры
данных, например массива или записи, иногда требуется несколько присваиваний.
К моменту передачи объекта в подпрограмму его данные уже должны быть
согласованы, поэтому при вызове предикат проверяется. В нашем примере
последняя проверка при вызове :ada:`Display_Tests` завершается ошибкой.
Предыдущее присваивание запланировало два теста на вторник, когда тестов быть
не должно.

Инварианты типа
---------------

Инварианты типов дают ещё один способ задать требования к типам. Выше мы
применяли предикаты к открытым типам. Инварианты предназначены исключительно
для *личных типов*. Если для типа :ada:`T` из пакета :ada:`P` задан
инвариант, то результаты операций над объектами типа :ada:`T`, доступные за
пределами пакета, должны удовлетворять этому инварианту.

Инвариант типа задаётся с помощью спецификации
:ada:`with Type_Invariant => <свойство>`. Как и в случае предиката,
*свойство* определяет условие, по которому мы проверяем соответствие объекта
типа :ada:`T` нашим требованиям. В этом смысле инвариант типа похож на
предикат для личного типа. Однако моменты проверки различаются, как показано
в таблице.

+------------+-----------------------------+-----------------------------+
| Элемент    | Проверка параметров         | Проверка при присваивании   |
|            | подпрограммы                |                             |
+============+=============================+=============================+
| Предикаты  | Для всех параметров         | При присваивании и явной    |
|            | :ada:`in` и :ada:`out`      | инициализации               |
+------------+-----------------------------+-----------------------------+
| Инварианты | Для параметров :ada:`out`   | При любой инициализации     |
| типов      | при возврате из             |                             |
|            | подпрограмм, объявленных в  |                             |
|            | том же видимом разделе      |                             |
+------------+-----------------------------+-----------------------------+

Перепишем пример с курсами, заменив динамический предикат инвариантом типа:

.. code:: ada run_button project=Courses.Intro_To_Ada.Contracts.Show_Type_Invariant
    :class: ada-run-expect-failure

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Calendar; use Ada.Calendar;

    with Ada.Containers.Vectors;

    with Ada.Strings.Unbounded;
    use  Ada.Strings.Unbounded;

    procedure Show_Type_Invariant is

       package Courses is
          type Course is private
            with Type_Invariant => Check (Course);

          type Course_Container is private;

          procedure Add (CC : in out Course_Container;
                         C  :        Course);

          function Init
            (Name                 : String;
             Start_Date, End_Date : Time)
             return Course;

          function Check (C : Course)
                          return Boolean;

       private
          type Course is record
             Name       : Unbounded_String;
             Start_Date : Time;
             End_Date   : Time;
          end record;

          function Check (C : Course)
                          return Boolean is
            (C.Start_Date <= C.End_Date);

          package Course_Vectors is new
            Ada.Containers.Vectors
              (Index_Type   => Natural,
               Element_Type => Course);

          type Course_Container is record
             V : Course_Vectors.Vector;
          end record;
       end Courses;

       package body Courses is
          procedure Add (CC : in out Course_Container;
                         C  :        Course) is
          begin
             CC.V.Append (C);
          end Add;

          function Init
            (Name                 : String;
             Start_Date, End_Date : Time)
             return Course is
          begin
             return
               Course'(Name       =>
                         To_Unbounded_String (Name),
                       Start_Date => Start_Date,
                       End_Date   => End_Date);
          end Init;
       end Courses;

       use Courses;

       CC : Course_Container;
    begin
       Add (CC,
            Init (Name       =>
                    "Intro to Photography",
                  Start_Date =>
                    Time_Of (2018, 5, 1),
                  End_Date   =>
                    Time_Of (2018, 5, 10)));

       --  Здесь ожидается ошибка при проверке
       --  инварианта типа
       Add (CC,
            Init (Name       =>
                    "Intro to Video Recording",
                  Start_Date =>
                    Time_Of (2019, 5, 1),
                  End_Date   =>
                    Time_Of (2018, 5, 10)));
    end Show_Type_Invariant;

Главное отличие состоит в том, что в предыдущем примере тип :ada:`Course` был
полностью описан в видимом разделе пакета :ada:`Courses`. В этом примере он
стал личным типом.
