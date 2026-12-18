Взаимодействие с языком C
=========================

.. include:: ../../../global.txt

Ada позволяет взаимодействовать с кодом на многих языках, включая C и C++.
В этой главе мы рассмотрим взаимодействие с C.

.. TODO: Add link to advanced course on C++

Многоязычный проект
-------------------

По умолчанию :program:`gprbuild` компилирует только исходные файлы на Ada.
Чтобы скомпилировать и файлы на C, нужно изменить файл проекта, который
использует :program:`gprbuild`. Добавим в него запись ``Languages``, как в
следующем примере:

.. code-block:: ada

    project Multilang is

       for Languages use ("ada", "c");

       for Source_Dirs use ("src");
       for Main use ("main.adb");
       for Object_Dir use "obj";

    end Multilang;

Соглашение о типах
------------------

Для взаимодействия с типами данных, объявленными в приложении на C, необходимо
указать аспект :ada:`Convention` в объявлении соответствующего типа на Ada. В
следующем примере мы описываем перечислимый тип :ada:`C_Enum`, объявленный в
исходном файле на C:

.. code:: ada run_button project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Enum

    procedure Show_C_Enum is

       type C_Enum is (A, B, C)
         with Convention => C;
       --  Для C_Enum действуют соглашения C
    begin
       null;
    end Show_C_Enum;

Для взаимодействия со встроенными типами C используется пакет
:ada:`Interfaces.C`, содержащий большинство необходимых определений
типов. Например:

.. code:: ada run_button project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Struct

    with Interfaces.C; use Interfaces.C;

    procedure Show_C_Struct is

       type c_struct is record
          a : int;
          b : long;
          c : unsigned;
          d : double;
       end record
         with Convention => C;

    begin
       null;
    end Show_C_Struct;

Здесь мы взаимодействуем со структурой C (:ada:`C_Struct`) и используем
соответствующие типы данных C (:c:`int`, :c:`long`, :c:`unsigned` и
:c:`double`). А вот объявление в C:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Struct

    !c_struct.h
    struct c_struct
    {
        int         a;
        long        b;
        unsigned    c;
        double      d;
    };

Подпрограммы на других языках
-----------------------------

Вызов подпрограмм C из Ada
~~~~~~~~~~~~~~~~~~~~~~~~~~

Мы используем аналогичный подход при взаимодействии с подпрограммами,
написанными на C. Рассмотрим следующее объявление в заголовочном файле
C:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Func

    !my_func.h
    int my_func (int a);

Вот соответствующее определение функции на C:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Func

    !my_func.c
    #include "my_func.h"

    int my_func (int a)
    {
        return a * 2;
    }

Чтобы вызвать эту функцию из Ada, воспользуемся аспектом :ada:`Import`.
Например:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Func

    with Interfaces.C; use Interfaces.C;
    with Ada.Text_IO;  use Ada.Text_IO;

    procedure Show_C_Func is

       function my_func (a : int) return int
         with
           Import        => True,
           Convention    => C;

       --  Импортируем функцию my_func из C.
       --  Теперь она доступна в Ada.

       V : int;
    begin
       V := my_func (2);
       Put_Line ("Result is " & int'Image (V));
    end Show_C_Func;

При необходимости в коде на Ada можно дать подпрограмме другое имя. Например,
назовём функцию :ada:`Get_Value`:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Func

    with Interfaces.C; use Interfaces.C;
    with Ada.Text_IO;  use Ada.Text_IO;

    procedure Show_C_Func is

       function Get_Value (a : int) return int
         with
           Import        => True,
           Convention    => C,
           External_Name => "my_func";

       --  Импортируем функцию my_func из C
       --  под именем Get_Value

       V : int;
    begin
       V := Get_Value (2);
       Put_Line ("Result is " & int'Image (V));
    end Show_C_Func;

Вызов подпрограмм Ada из C
~~~~~~~~~~~~~~~~~~~~~~~~~~

Вы также можете вызывать подпрограммы на Ada из приложений на C. Для этого
служит аспект :ada:`Export`. Например:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Ada_Func

    with Interfaces.C; use Interfaces.C;

    package C_API is

       function My_Func (a : int) return int
         with
           Export        => True,
           Convention    => C,
           External_Name => "my_func";

    end C_API;

Вот соответствующее тело пакета с реализацией этой функции:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Ada_Func

    package body C_API is

       function My_Func (a : int) return int is
       begin
          return a * 2;
       end My_Func;

    end C_API;

На стороне C поступаем так, как если бы функция была написана на C. Просто
объявляем её с помощью ключевого слова :c:`extern`:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.C_Ada_Func

    !main.c
    #include <stdio.h>

    extern int my_func (int a);

    int main (int argc, char **argv) {

      int v = my_func(2);

      printf("Result is %d\n", v);

      return 0;
    }

Внешние переменные
------------------

Использование глобальных переменных C в Ada
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Глобальные переменные из кода на C импортируются так же, как подпрограммы. Для
каждой переменной указываем аспекты :ada:`Import` и :ada:`Convention`.

Воспользуемся примером из предыдущего раздела. Добавим глобальную переменную
:c:`func_cnt` для подсчёта вызовов функции :c:`my_func`:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Vars

    !test.h
    extern int func_cnt;

    int my_func (int a);

Переменная объявлена в файле на C. Функция :c:`my_func` увеличивает её
значение при каждом вызове:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Vars

    !test.c
    #include "test.h"

    int func_cnt = 0;

    int my_func (int a)
    {
      func_cnt++;

      return a * 2;
    }

В коде на Ada мы просто обращаемся к внешней переменной:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.Ada_C_Vars

    with Interfaces.C; use Interfaces.C;
    with Ada.Text_IO;  use Ada.Text_IO;

    procedure Show_C_Func is

       function my_func (a : int) return int
         with
           Import     => True,
           Convention => C;

       V : int;

       func_cnt : int
         with
           Import        => True,
           Convention    => C;
       --  Нам доступна переменная func_cnt
       --  из файла test.c

    begin
       V := my_func (1);
       V := my_func (2);
       V := my_func (3);

       Put_Line ("Result is "
                 & int'Image (V));

       Put_Line ("Function was called "
                 & int'Image (func_cnt)
                 & " times");
    end Show_C_Func;

Запустив приложение, мы увидим, что значение счётчика равно числу вызовов
:c:`my_func`.

Как и в случае с подпрограммами, с помощью аспекта :ada:`External_Name` мы
можем выбрать для переменной в приложении на Ada другое имя.

Использование переменных Ada в C
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

В приложениях на C можно использовать и переменные, объявленные в исходных
файлах на Ada. Как и для подпрограмм, для этого служит аспект :ada:`Export`.

Снова добавим в наш пример счётчик, но на этот раз будем увеличивать его
значение в коде на Ada:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Ada_Vars

    with Interfaces.C; use Interfaces.C;

    package C_API is

       func_cnt : int := 0
         with
           Export     => True,
           Convention => C;

       function My_Func (a : int) return int
         with
           Export        => True,
           Convention    => C,
           External_Name => "my_func";

    end C_API;

Значение переменной увеличивается в :ada:`My_Func`:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Ada_Vars

    package body C_API is

       function My_Func (a : int) return int is
       begin
          func_cnt := func_cnt + 1;
          return a * 2;
       end My_Func;

    end C_API;

В приложении на C нам достаточно объявить переменную, чтобы пользоваться ею:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.C_Ada_Vars

    !main.c
    #include <stdio.h>

    extern int my_func (int a);

    extern int func_cnt;

    int main (int argc, char **argv) {

      int v;

      v = my_func(1);
      v = my_func(2);
      v = my_func(3);

      printf("Result is %d\n", v);

      printf("Function was called %d times\n",
             func_cnt);

      return 0;
    }

Запустив приложение, мы снова увидим, что значение счётчика равно числу
вызовов :c:`my_func`.

Автоматическое создание связок
------------------------------

В приведённых выше примерах мы вручную добавляли в код на Ada аспекты, чтобы
согласовать объявления с исходным кодом на C. Это называется созданием
*связки*. Процесс можно автоматизировать с помощью ключа компилятора
``-fdump-ada-spec``, который формирует спецификацию на Ada. Для иллюстрации
вернёмся к предыдущему примеру.

Напомним содержимое заголовочного файла C:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds

    !test.h
    extern int func_cnt;

    int my_func (int a);

Чтобы создать связку на Ada, вызовем компилятор следующим образом:

.. code-block:: sh

    gcc -c -fdump-ada-spec -C ./test.h

В результате получим файл спецификации на Ada с именем :file:`test_h.ads`:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds
    :class: nosyntax-check

    pragma Ada_2005;
    pragma Style_Checks (Off);

    with Interfaces.C; use Interfaces.C;

    package test_h is

       func_cnt : aliased int;  -- ./test.h:3
       pragma Import (C, func_cnt, "func_cnt");

       function my_func (arg1 : int) return int;  -- ./test.h:5
       pragma Import (C, my_func, "my_func");

    end test_h;

Теперь достаточно сослаться на пакет :file:`test_h` в приложении на Ada:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds

    with Interfaces.C; use Interfaces.C;
    with Ada.Text_IO;  use Ada.Text_IO;
    with test_h;       use test_h;

    procedure Show_C_Func is
       V : int;
    begin
       V := my_func (1);
       V := my_func (2);
       V := my_func (3);

       Put_Line ("Result is "
                 & int'Image (V));

       Put_Line ("Function was called "
                 & int'Image (func_cnt)
                 & " times");
    end Show_C_Func;

При использовании ``-fdump-ada-spec`` можно задать имя родительского модуля
для создаваемых связок с помощью ключа ``-fada-spec-parent``:

.. code-block:: sh

    gcc -c -fdump-ada-spec -fada-spec-parent=Ext_C_Code -C ./test.h

В результате получим файл :file:`ext_c_code-test_h.ads`:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_2
    :class: ada-syntax-only

    package Ext_C_Code.test_h is

       --  Автоматически созданные связки...

    end Ext_C_Code.test_h;

Адаптация связок
~~~~~~~~~~~~~~~~

При создании связок по заголовочному файлу C компилятору иногда приходится
угадывать, как представить то или иное объявление на Ada. Результат не всегда
совпадает с нашими ожиданиями. Например, если функция принимает в качестве
аргументов указатели, компилятор может выбрать для одного или нескольких из
них тип :ada:`System.Address`. Как мы вскоре увидим, такой подход работает,
хотя программист, прочитав заголовочный файл C, обычно предложил бы другое
решение. Рассмотрим пример.

Начнем с такого заголовочного файла C:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_3

    !test.h
    struct test;

    struct test * test_create(void);

    void test_destroy(struct test *t);

    void test_reset(struct test *t);

    void test_set_name(struct test *t,
                       char        *name);

    void test_set_address(struct test *t,
                          char        *address);

    void test_display(const struct test *t);

А вот соответствующая реализация на C:

.. code:: c no_button manual_chop project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_3

    !test.c
    #include <stdlib.h>
    #include <string.h>
    #include <stdio.h>

    #include "test.h"

    struct test {
      char name[80];
      char address[120];
    };

    static size_t
    strlcpy_stat(char       *dst,
                 const char *src,
                 size_t      dstsize)
    {
      size_t len = strlen(src);
      if (dstsize) {
        size_t bl = (len < dstsize-1 ?
                       len : dstsize-1);
        ((char*)memcpy(dst, src, bl))[bl] = 0;
      }
      return len;
    }

    struct test * test_create(void)
    {
      return malloc (sizeof (struct test));
    }

    void test_destroy(struct test *t)
    {
      if (t != NULL) {
        free(t);
      }
    }

    void test_reset(struct test *t)
    {
      t->name[0]    = '\0';
      t->address[0] = '\0';
    }

    void test_set_name(struct test *t,
                       char        *name)
    {
      strlcpy_stat(t->name,
                   name,
                   sizeof(t->name));
    }

    void test_set_address(struct test *t,
                          char        *address)
    {
      strlcpy_stat(t->address,
                   address,
                   sizeof(t->address));
    }

    void test_display(const struct test *t)
    {
      printf("Name:    %s\n", t->name);
      printf("Address: %s\n", t->address);
    }

Теперь создадим связки:

.. code-block:: sh

    gcc -c -fdump-ada-spec -C ./test.h

В файле :file:`test_h.ads` получим следующую спецификацию:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_3
    :class: nosyntax-check

    pragma Ada_2005;
    pragma Style_Checks (Off);

    with Interfaces.C; use Interfaces.C;
    with System;
    with Interfaces.C.Strings;

    package test_h is

       --  Пустая структура test пропущена

       function test_create return System.Address;  -- ./test.h:5
       pragma Import (C, test_create, "test_create");

       procedure test_destroy (arg1 : System.Address);  -- ./test.h:7
       pragma Import (C, test_destroy, "test_destroy");

       procedure test_reset (arg1 : System.Address);  -- ./test.h:9
       pragma Import (C, test_reset, "test_reset");

       procedure test_set_name (arg1 : System.Address; arg2 : Interfaces.C.Strings.chars_ptr);  -- ./test.h:11
       pragma Import (C, test_set_name, "test_set_name");

       procedure test_set_address (arg1 : System.Address; arg2 : Interfaces.C.Strings.chars_ptr);  -- ./test.h:13
       pragma Import (C, test_set_address, "test_set_address");

       procedure test_display (arg1 : System.Address);  -- ./test.h:15
       pragma Import (C, test_display, "test_display");

    end test_h;

Как видим, генератор связок пропускает объявление :c:`struct test` и заменяет
все ссылки на структуру :c:`test` адресами (:ada:`System.Address`). Тем не
менее этих связок достаточно, чтобы написать тестовое приложение на Ada:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_3

    with Ada.Text_IO; use Ada.Text_IO;

    with Interfaces.C;
    use  Interfaces.C;

    with Interfaces.C.Strings;
    use  Interfaces.C.Strings;

    with test_h; use test_h;

    with System;

    procedure Show_Automatic_C_Struct_Bindings is

       Name    : constant chars_ptr :=
         New_String ("John Doe");
       Address : constant chars_ptr :=
         New_String ("Small Town");

       T : System.Address := test_create;

    begin
       test_reset (T);
       test_set_name (T, Name);
       test_set_address (T, Address);

       test_display (T);
       test_destroy (T);
    end Show_Automatic_C_Struct_Bindings;

С автоматически созданными связками программа успешно собирается. Однако нам
хотелось бы, чтобы связки на Ada точнее отражали смысл объявлений в
заголовочном файле C. Для этого придётся изучить файл вручную. К счастью, за
основу можно взять автоматически созданные связки и адаптировать их к нашим
потребностям. Например, сделаем следующее:

    #. Определим тип :ada:`Test` на основе :ada:`System.Address` и будем
       использовать его во всех соответствующих функциях.

    #. Удалим префикс ``test_`` во всех операциях с типом :ada:`Test`.

Вот итоговая версия спецификации:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_3
    :class: nosyntax-check

    with System;

    with Interfaces.C; use Interfaces.C;
    with Interfaces.C.Strings;

    package adapted_test_h is

       type Test is new System.Address;

       function Create return Test;
       pragma Import (C, Create, "test_create");

       procedure Destroy (T : Test);
       pragma Import (C, Destroy, "test_destroy");

       procedure Reset (T : Test);
       pragma Import (C, Reset, "test_reset");

       procedure Set_Name (T    : Test;
                           Name : Interfaces.C.Strings.chars_ptr);  -- ./test.h:11
       pragma Import (C, Set_Name, "test_set_name");

       procedure Set_Address (T       : Test;
                              Address : Interfaces.C.Strings.chars_ptr);
       pragma Import (C, Set_Address, "test_set_address");

       procedure Display (T : Test);  -- ./test.h:15
       pragma Import (C, Display, "test_display");

    end adapted_test_h;

А вот тело процедуры на Ada, использующей эту спецификацию:

.. code:: ada no_button project=Courses.Intro_To_Ada.Interfacing_With_C.C_Binds_3

    with Interfaces.C;
    use  Interfaces.C;

    with Interfaces.C.Strings;
    use  Interfaces.C.Strings;

    with adapted_test_h; use  adapted_test_h;

    with System;

    procedure Show_Adapted_C_Struct_Bindings is

       Name    : constant chars_ptr :=
         New_String ("John Doe");
       Address : constant chars_ptr :=
         New_String ("Small Town");

       T : Test := Create;

    begin
       Reset (T);
       Set_Name (T, Name);
       Set_Address (T, Address);

       Display (T);
       Destroy (T);
    end Show_Adapted_C_Struct_Bindings;

Теперь мы можем использовать тип :ada:`Test` и его операции в понятной и
удобочитаемой форме.
