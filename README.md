# Введение в язык программирования Ada

Русская редакция «Introduction to Ada» от 18 декабря 2026 года. Учебник Рафаэля Амьяра и Густаво А. Хоффмана для тех, кто уже знаком с основами программирования. В книге рассматривается Ada 2012.

**[Скачать книгу в PDF](https://github.com/zel0th/intro-to-ada-ru/raw/main/intro-to-ada-ru-2026.pdf)** · [Примеры программ](https://github.com/zel0th/intro-to-ada-ru/raw/main/intro-to-ada-ru-examples.zip) · [Текст по главам](content/courses/intro-to-ada-ru/chapters) · [Что изменилось с 2022 года](intro-to-ada-ru-2026.md)

В основе издания лежат [курс AdaCore](https://github.com/AdaCore/learn/tree/ee32ee5e82eb274521b72d78607b2473a075d802/content/courses/intro-to-ada) и [перевод Максима Резника](https://github.com/reznikmm/learn/tree/58b5e37d129db2d1234f6cda280ca85fac9733db/content/courses/intro-to-ada-ru). Рецензент оригинала — Ричард Кеннер. Перевод дополнен по исходникам декабря 2026 года, исправлена разметка, переведены поясняющие комментарии. Книга и перевод доступны на условиях [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.ru).

## Как найти пример

В архиве откройте каталог `projects`. Точки в имени проекта разделяют имена вложенных каталогов. Последний каталог назван по контрольной сумме MD5 под листингом. Если в нём есть файл `main.gpr`, откройте его в GNAT Studio. Для некоторых примеров в книге разбирается ожидаемая ошибка компиляции.

## Как собрать русское издание

Проверено с Python 3.14, Sphinx 9.2.0, GNAT FSF 15.3 и TeX Live 2026. В PATH должны быть доступны `gnatchop` с компилятором GNAT, `xelatex` и `latexmk`. Для TeX нужны пакеты Sphinx, XeTeX, polyglossia, русские переносы, fncychap, pdfpages, pdflscape, pmboxdraw, unicode-math, ellipse, fontawesome7, а также шрифты DejaVu Sans и DejaVu Sans Mono. В Linux подойдут пакеты TeX Live из списка [зависимостей AdaCore](.github/workflows/sphinx-books-tests.js.yml) с добавлением `texlive-lang-cyrillic`.

Выполните из корня репозитория в отдельном виртуальном окружении Python.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r frontend/requirements.txt -e frontend/python/rst_code_example_pipeline
python build-ru.py
```

Скрипт создаёт `intro-to-ada-ru-2026.pdf` и `intro-to-ada-ru-examples.zip` в корне репозитория. Он проверяет соответствие контрольных сумм, извлекает примеры и использует сохранённые сообщения компилятора и вывод программ из [печатной версии AdaCore](https://learn.adacore.com/pdf_books/courses/intro-to-ada.pdf). Примеры при сборке книги не запускаются. После изменения кода или комментариев следует сверить новые идентификаторы с `content/courses/intro-to-ada-ru/example-output.json`. Параметр `--examples-only` ограничивает сборку архивом примеров.

Ниже сохранена исходная документация AdaCore по сборке всего сайта.

---

# learn.adacore.com

Sources for AdaCore's learn.adacore.com website

---

![Typescript Test Suite](https://github.com/AdaCore/learn/workflows/Typescript%20Test%20Suite/badge.svg)
![Sphinx Plugin Tests](https://github.com/AdaCore/learn/workflows/Sphinx%20Plugin%20Tests/badge.svg)
![Sphinx Content Tests](https://github.com/AdaCore/learn/workflows/Sphinx%20Content%20Tests/badge.svg)

## Requirements

This project requires Vagrant and VirtualBox

## Getting started

To setup for development run:

```
$ vagrant up
```

This will spin up two VMs:

- web: Is the build system for the frontend web content. This includes the
webpack build system and sphinx build.

- epub: Is the publishing server. This includes all packages needed to
generate the learn website.

To build and start the development server for the frontend, run:

```
$ vagrant ssh web

# The following commands will be run inside the vm

$ source /vagrant/venv/bin/activate
$ cd /vagrant/frontend
$ pnpm run dev
```

This will run webpack on the typescript and scss, then sphinx for the rst
using `make local` which will point the widgets at 127.0.0.1:8000

You can then point your browser on your host to 127.0.0.1:8080 to see the learn
website being served from vagrant.

### Building a single course or lab (faster dev builds)

By default `pnpm run dev` rebuilds the entire content tree.
If you are working on a single unit you can limit both the Sphinx build and the
watched file set to that unit by setting the `UNIT` environment variable:

```bash
# Inside the web VM, in /vagrant/frontend:
UNIT=courses/intro-to-ada          pnpm run dev
UNIT=labs/intro-to-ada             pnpm run dev
```

You can also invoke the Sphinx step directly without the webpack server:

```bash
make local UNIT=courses/intro-to-ada
```

`UNIT` must be a path relative to the `content/` directory. Every unit with a
`conf.ini` file at its root is supported (all courses, labs, and booklets).
When `UNIT` is unset the behaviour is unchanged: the full site is built.

## Generate content for publishing

To build and start the publishing server, run:

```
$ vagrant ssh epub

# The following commands will be run inside the VM

$ cd /vagrant
$ source venv/bin/activate
$ make site
```

This will build the content for the learn website. You can find it in the
`/vagrant/frontend/dist` directory.

Once you have generated the content for the website, you can test it by coping
the files (from your local clone of the repository) to a temporary folder and
starting a local server. For example:

```bash
LEARN_TEST=$(mktemp -d)

rsync -avz ./frontend/dist/html/       ${LEARN_TEST}/
rsync -avz ./frontend/dist/pdf_books/  ${LEARN_TEST}/pdf_books/
rsync -avz ./frontend/dist/epub_books/ ${LEARN_TEST}/epub_books/
rsync -avz ./frontend/dist/zip/        ${LEARN_TEST}/zip/

rm -r ${LEARN_TEST}/_sources
rm -r ${LEARN_TEST}/_plantuml

( cd ${LEARN_TEST} && python3 -m http.server 8001 )
```

You can then point your browser on your host to 127.0.0.1:8001 to see the learn
website being served from the local Python-based HTTP server.

## Testing the source-code examples

The ReST files found in the [content directory](content) have `.. code:: ada`
blocks that contain source-code examples. To test the expected behavior of
those examples, a test script called `compile_blocks.py` is available, as well
as the `rst_code_example_pipeline` package.

To make use of this test infrastructure, the best approach is to start the
Vagrant publishing server (`epub`). The Python environment is configured
automatically during provisioning.

To check the published course examples, run this command from the repository
root in the VM.

```sh
make -C frontend test_content
```

The command also writes the downloadable example sources to
`frontend/dist/zip/learning-ada_code.zip`.


### Using the `compile_blocks.py` script

After the environment is set, running `compile_blocks.py --help` displays the help
message:

```sh
python3 tests/compile_blocks.py --help
```

To test the code examples from a specific course, select the ReST files from
that course and specify them as arguments to the `compile_blocks.py` script.
For example, to test the
[Introduction to Ada course](content/courses/intro-to-ada), run:

```sh
python3 tests/compile_blocks.py \
  $(find ../content/courses/intro-to-ada/ -name '*.rst')
```


#### Verbose mode

For more verbosity, just add the `--verbose` switch. For example:

```sh
python3 tests/compile_blocks.py \
  --verbose                     \
  $(find ../content/courses/intro-to-ada/ -name '*.rst')
```


#### Keep the build directory

To store the build files in a specific directory, just use the `--build-dir`
switch and specify the directory. Also, use the `--keep_files` switch to
prevent that directory from being deleted after the test is complete. For
example:

```sh
python3 tests/compile_blocks.py \
  --keep_files                  \
  --build-dir test_output       \
  --verbose                     \
  $(find ../content/courses/intro-to-ada/ -name '*.rst')
```


#### Single ReST file

To test a single ReST file, specify just that file instead of multiple ReST
files:

```sh
python3 tests/compile_blocks.py \
  ../content/index.rst
```

#### Single code block

To test just a single code block from the ReST file, use the `--code-block-at`
switch:

```sh
python3 tests/compile_blocks.py \
  --code-block-at=28            \
  ../content/courses/intro-to-ada/chapters/imperative_language.rst
```


#### Maximum number of columns

To check whether a maximum limit of 80 columns per line is respected in the
code examples, use the `--max_columns` switch:

```sh
python3 tests/compile_blocks.py \
  --max-columns 80              \
  ../content/index.rst
```


### Using the rst_code_example_pipeline package

The [rst_code_example_pipeline package](frontend/python/rst_code_example_pipeline) contains the
actual Python modules that are called by the `compile_blocks.py` script. It's
possible to use them directly via the installed entry points:

- `extract-code` extracts all code blocks and stores into the specified
  directory;

- `check-code` checks each code block from the specified directory.

For example, to build the source-code examples from the
[Introduction to Ada course](content/courses/intro-to-ada), run:

```sh
extract-code                                       \
  --build-dir test_output                                \
  $(find ../content/courses/intro-to-ada/ -name '*.rst')

check-code                                         \
  --build-dir test_output
```

For more examples and alternative configurations, please refer to the
[README of the rst_code_example_pipeline package](frontend/python/rst_code_example_pipeline/README.md)
