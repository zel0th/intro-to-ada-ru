Стандартная библиотека: Численные методы
========================================

.. include:: ../../../global.txt

Стандартная библиотека поддерживает распространённые операции над числами
с плавающей запятой, комплексными числами и матрицами. Кратко рассмотрим
эти операции.

Элементарные функции
--------------------

Пакет :ada:`Ada.Numerics.Elementary_Functions` содержит функции для чисел
с плавающей запятой. К ним относятся квадратный корень, логарифм и
тригонометрические функции, например синус и косинус.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Numerics.Show_Elem_Math

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Numerics; use Ada.Numerics;

    with Ada.Numerics.Elementary_Functions;
    use  Ada.Numerics.Elementary_Functions;

    procedure Show_Elem_Math is
       X : Float;
    begin
       X := 2.0;
       Put_Line ("Square root of "
                 & Float'Image (X)
                 & " is "
                 & Float'Image (Sqrt (X)));

       X := e;
       Put_Line ("Natural log of "
                 & Float'Image (X)
                 & " is "
                 & Float'Image (Log (X)));

       X := 10.0 ** 6.0;
       Put_Line ("Log_10      of "
                 & Float'Image (X)
                 & " is "
                 & Float'Image (Log (X, 10.0)));

       X := 2.0 ** 8.0;
       Put_Line ("Log_2       of "
                 & Float'Image (X)
                 & " is "
                 & Float'Image (Log (X, 2.0)));

       X := Pi;
       Put_Line ("Cos         of "
                 & Float'Image (X)
                 & " is "
                 & Float'Image (Cos (X)));

       X := -1.0;
       Put_Line ("Arccos      of "
                 & Float'Image (X)
                 & " is "
                 & Float'Image (Arccos (X)));
    end Show_Elem_Math;

Здесь мы используем стандартные константы :ada:`e` и :ada:`Pi` из пакета
:ada:`Ada.Numerics`.

Пакет :ada:`Ada.Numerics.Elementary_Functions` предоставляет операции для типа
:ada:`Float`. Аналогичные пакеты есть для типов :ada:`Long_Float` и
:ada:`Long_Long_Float`.
Например, пакет :ada:`Ada.Numerics.Long_Elementary_Functions` предлагает тот
же набор операций для типа :ada:`Long_Float`.
Настраиваемый пакет :ada:`Ada.Numerics.Generic_Elementary_Functions`
позволяет получить тот же набор операций для собственного типа с плавающей
запятой. Так, пакет :ada:`Elementary_Functions` определяется следующим образом.

.. code-block:: ada

       package Elementary_Functions is new
         Ada.Numerics.Generic_Elementary_Functions (Float);


.. _Intro_Ada_Random_Number_Generation:

Генерация случайных чисел
-------------------------

Пакет :ada:`Ada.Numerics.Float_Random` предоставляет простой генератор
случайных чисел с диапазоном от 0,0 до 1,0. Чтобы использовать его, объявите
генератор :ada:`G`, который вы затем передадите в :ada:`Random`. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Numerics.Show_Float_Random_Num
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;  use Ada.Text_IO;

    with Ada.Numerics.Float_Random;
    use  Ada.Numerics.Float_Random;

    procedure Show_Float_Random_Num is
       G : Generator;
       X : Uniformly_Distributed;
    begin
       Reset (G);

       Put_Line ("Some random numbers between "
                 & Float'Image
                     (Uniformly_Distributed'First)
                 & " and "
                 & Float'Image
                     (Uniformly_Distributed'Last)
                 & ":");
       for I in 1 .. 15 loop
          X := Random (G);
          Put_Line (Float'Image (X));
       end loop;
    end Show_Float_Random_Num;

В стандартной библиотеке есть и генератор случайных значений дискретного
типа. Он входит в настраиваемый пакет :ada:`Ada.Numerics.Discrete_Random`.
Создавая экземпляр пакета, мы выбираем дискретный тип и тем самым задаём
диапазон значений. Следующая программа выводит случайные целые числа
от 1 до 10.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Numerics.Show_Discrete_Random_Num
    :class: ada-run-expect-variable-output

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Numerics.Discrete_Random;

    procedure Show_Discrete_Random_Num is

       subtype Random_Range is Integer range 1 .. 10;

       package R is new
         Ada.Numerics.Discrete_Random (Random_Range);
       use R;

       G : Generator;
       X : Random_Range;
    begin
       Reset (G);

       Put_Line ("Some random numbers between "
                 & Integer'Image (Random_Range'First)
                 & " and "
                 & Integer'Image (Random_Range'Last)
                 & ":");

       for I in 1 .. 15 loop
          X := Random (G);
          Put_Line (Integer'Image (X));
       end loop;
    end Show_Discrete_Random_Num;

Для создания экземпляра :ada:`R` мы выбрали подтип :ada:`Random_Range`
с диапазоном от 1 до 10. Чтобы получать случайные целые числа от 0 до 20,
достаточно изменить объявление этого подтипа. Для получения вещественных
значений с плавающей или фиксированной запятой результат генератора
следует преобразовать к нужному типу.

Комплексные числа
-----------------

Пакет :ada:`Ada.Numerics.Complex_Types` определяет типы комплексных чисел,
а :ada:`Ada.Numerics.Complex_Elementary_Functions` предоставляет для них
функции, аналогичные функциям пакета :ada:`Ada.Numerics.Elementary_Functions`.
Для ввода и вывода комплексных чисел служит пакет :ada:`Ada.Text_IO.Complex_IO`.
В следующем примере мы объявляем переменные типа :ada:`Complex` и
инициализируем их с помощью агрегатов.

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Numerics.Show_Elem_Math

    with Ada.Text_IO;  use Ada.Text_IO;
    with Ada.Numerics; use Ada.Numerics;

    with Ada.Numerics.Complex_Types;
    use  Ada.Numerics.Complex_Types;

    with Ada.Numerics.Complex_Elementary_Functions;
    use  Ada.Numerics.Complex_Elementary_Functions;

    with Ada.Text_IO.Complex_IO;

    procedure Show_Elem_Math is

       package C_IO is new
         Ada.Text_IO.Complex_IO (Complex_Types);
       use C_IO;

       X, Y  : Complex;
       R, Th : Float;
    begin
       X := (2.0, -1.0);
       Y := (3.0,  4.0);

       Put (X);
       Put (" * ");
       Put (Y);
       Put (" is ");
       Put (X * Y);
       New_Line;
       New_Line;

       R  := 3.0;
       Th := Pi / 2.0;
       X  := Compose_From_Polar (R, Th);
       --  Другие варианты:
       --  X := R * Exp ((0.0, Th));
       --  X := R * e ** Complex'(0.0, Th);

       Put ("Polar form:    "
            & Float'Image (R)  & " * e**(i * "
            & Float'Image (Th) & ")");
       New_Line;

       Put ("Modulus     of ");
       Put (X);
       Put (" is ");
       Put (Float'Image (abs X));
       New_Line;

       Put ("Argument    of ");
       Put (X);
       Put (" is ");
       Put (Float'Image (Argument (X)));
       New_Line;
       New_Line;

       Put ("Sqrt        of ");
       Put (X);
       Put (" is ");
       Put (Sqrt (X));
       New_Line;
    end Show_Elem_Math;

Для комплексных чисел определены как обычные операции, например :ada:`*`
и :ada:`+`, так и функции комплексного аргумента, в том числе :ada:`Argument`
и :ada:`Exp`. В декартовой системе координат комплексное число задают
агрегатом из действительной и мнимой частей. Если известны модуль и аргумент,
число получают с помощью функции :ada:`Compose_From_Polar`.

В пакете :ada:`Ada.Numerics.Complex_Types` вещественная и мнимая части
имеют тип :ada:`Float`. С такими же числами работают функции пакета
:ada:`Ada.Numerics.Complex_Elementary_Functions`.
Аналогичные пакеты есть для типов :ada:`Long_Float` и :ada:`Long_Long_Float`.
Для любого предопределённого или пользовательского типа с плавающей запятой
подойдут настраиваемые пакеты :ada:`Ada.Numerics.Generic_Complex_Types`
и :ada:`Ada.Numerics.Generic_Complex_Elementary_Functions`.

.. code-block:: ada

    with Ada.Numerics.Generic_Complex_Types;
    with Ada.Numerics.Generic_Complex_Elementary_Functions;
    with Ada.Text_IO.Complex_IO;

    procedure Show_Elem_Math is

       package Complex_Types is new
         Ada.Numerics.Generic_Complex_Types (Float);
       use Complex_Types;

       package Elementary_Functions is new
         Ada.Numerics.Generic_Complex_Elementary_Functions
           (Complex_Types);
       use Elementary_Functions;

       package C_IO is new Ada.Text_IO.Complex_IO
         (Complex_Types);
       use C_IO;

       X, Y  : Complex;
       R, Th : Float;

Работа с векторами и матрицами
------------------------------

Пакет :ada:`Ada.Numerics.Real_Arrays` обеспечивает поддержку векторов и матриц.
Он включает в себя типичные операции с матрицами, такие как обращение,
нахождение определителя и собственных значений, а также более простые
операции, такие как сложение и умножение матриц. Вы можете объявлять векторы и
матрицы, используя типы :ada:`Real_Vector` и :ada:`Real_Matrix` соответственно.

В следующем примере используются некоторые операции из пакета
:ada:`Ada.Numerics.Real_Arrays`:

.. code:: ada run_button project=Courses.Intro_To_Ada.Standard_Library.Numerics.Show_Matrix

    with Ada.Text_IO;  use Ada.Text_IO;

    with Ada.Numerics.Real_Arrays;
    use  Ada.Numerics.Real_Arrays;

    procedure Show_Matrix is

       procedure Put_Vector (V : Real_Vector) is
       begin
          Put ("    (");
          for I in V'Range loop
             Put (Float'Image (V (I)) & " ");
          end loop;
          Put_Line (")");
       end Put_Vector;

       procedure Put_Matrix (M : Real_Matrix) is
       begin
          for I in M'Range (1) loop
             Put ("    (");
             for J in M'Range (2) loop
                Put (Float'Image (M (I, J)) & " ");
             end loop;
             Put_Line (")");
          end loop;
       end Put_Matrix;

       V1       : Real_Vector := (1.0, 3.0);
       V2       : Real_Vector := (75.0, 11.0);

       M1       : Real_Matrix :=
                    ((1.0, 5.0, 1.0),
                     (2.0, 2.0, 1.0));
       M2       : Real_Matrix :=
                    ((31.0, 11.0, 10.0),
                     (34.0, 16.0, 11.0),
                     (32.0, 12.0, 10.0),
                     (31.0, 13.0, 10.0));
       M3       : Real_Matrix := ((1.0, 2.0),
                                  (2.0, 3.0));
    begin
       Put_Line ("V1");
       Put_Vector (V1);
       Put_Line ("V2");
       Put_Vector (V2);
       Put_Line ("V1 * V2 =");
       Put_Line ("    "
                 & Float'Image (V1 * V2));
       Put_Line ("V1 * V2 =");
       Put_Matrix (V1 * V2);
       New_Line;

       Put_Line ("M1");
       Put_Matrix (M1);
       Put_Line ("M2");
       Put_Matrix (M2);
       Put_Line ("M2 * Transpose(M1) =");
       Put_Matrix (M2 * Transpose (M1));
       New_Line;

       Put_Line ("M3");
       Put_Matrix (M3);
       Put_Line ("Inverse (M3) =");
       Put_Matrix (Inverse (M3));
       Put_Line ("abs Inverse (M3) =");
       Put_Matrix (abs Inverse (M3));
       Put_Line ("Determinant (M3) =");
       Put_Line ("    "
                 & Float'Image (Determinant (M3)));
       Put_Line ("Solve (M3, V1) =");
       Put_Vector (Solve (M3, V1));
       Put_Line ("Eigenvalues (M3) =");
       Put_Vector (Eigenvalues (M3));
       New_Line;
    end Show_Matrix;

Если размеры матрицы не заданы, они определяются автоматически по агрегату,
которым её инициализируют. Диапазоны индексов также задают явно.

.. code-block:: ada

       M1       : Real_Matrix (1 .. 2, 1 .. 3) :=
                    ((1.0, 5.0, 1.0),
                     (2.0, 2.0, 1.0));

Пакет :ada:`Ada.Numerics.Real_Arrays` предоставляет операции для типа
:ada:`Float`. Аналогичные пакеты доступны для типов :ada:`Long_Float` и
:ada:`Long_Long_Float`.
Кроме того, настраиваемый пакет :ada:`Ada.Numerics.Generic_Real_Arrays`
можно использовать для пользовательских типов с плавающей запятой.
Так, пакет :ada:`Real_Arrays` определяется следующим образом.

.. code-block:: ada

       package Real_Arrays is new
         Ada.Numerics.Generic_Real_Arrays (Float);
