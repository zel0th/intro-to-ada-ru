"""Build the Russian book from its RST files and package its Ada examples."""
from collections import Counter
from pathlib import Path
import json
import os
import re
import subprocess
import sys
import zipfile

ROOT = Path(__file__).resolve().parent
BOOK = ROOT / 'content/courses/intro-to-ada-ru'
DIST = ROOT / 'frontend/dist/intro-to-ada-ru'
EXAMPLES = DIST / 'examples'
LATEX = DIST / 'latex'
PDF = ROOT / 'intro-to-ada-ru-2026.pdf'
ZIP = ROOT / 'intro-to-ada-ru-examples.zip'


def run(*command, cwd=ROOT, **env):
    subprocess.run(command, cwd=cwd, check=True, env={**os.environ, **env})


def examples():
    """Keep AdaCore's project IDs. Match the printed hashes to Russian sources."""
    chapters = sorted((BOOK / 'chapters').glob('*.rst'))
    results = json.loads((BOOK / 'example-output.json').read_text(encoding='utf-8'))
    run('extract-code', '--build-dir', EXAMPLES, *chapters)
    sources = {}
    for path in sorted((EXAMPLES / 'projects').rglob('block_info.json')):
        item = json.loads(path.read_text(encoding='utf-8'))
        key = item['project'] + '/' + item['accumulated_text_hash_short']
        if key in results:
            sources[key] = path.parent
    if results.keys() != sources.keys():
        raise ValueError('Example references changed: ' + str(results.keys() - sources.keys()))
    # Keep only source files. Machine-specific paths from the build cache
    # (block_info.json), logs and links do not belong in a published ZIP.
    with zipfile.ZipFile(ZIP, 'w', zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        archive.writestr('README.txt', (
            'Introduction to Ada. Raphaël Amiard, Gustavo A. Hoffmann, AdaCore.\n'
            'Русская редакция 2026 года на основе перевода Максима Резника.\n'
            'https://github.com/zel0th/intro-to-ada-ru\n'
            'https://creativecommons.org/licenses/by-sa/4.0/\n'
            'Имена каталогов соответствуют полям «Проект» и MD5 в книге.\n'
            'Откройте main.gpr в GNAT Studio. В отдельных каталогах находятся\n'
            'лишь фрагменты. Некоторые программы намеренно содержат ошибки.\n'))
        for key, path in sorted(sources.items()):
            # A transcript is part of the text of the book. No student code is run.
            for kind, output in results[key].items():
                if kind not in ('run', 'build'):
                    raise ValueError(kind)
                (path / (kind + '.log')).write_text(output + '\n', encoding='utf-8')
            for src in sorted(path.iterdir()):
                if not src.is_symlink() and src.suffix in {'.ads', '.adb', '.gpr', '.adc', '.h', '.c'}:
                    archive.write(src, src.relative_to(EXAMPLES))
    return results


def build(results):
    run('sphinx-build', '-W', '-n', '-E', '-b', 'latex', '-c', ROOT / 'frontend/sphinx',
        BOOK, LATEX, cwd=ROOT / 'frontend', GEN_LEARN_SITE='yes',
        SPHINX_CONF_INI=str(BOOK / 'conf.ini'), SRC_TEST_DIR=str(EXAMPLES),
        HIDDEN_BOOKS=str(ROOT / 'content/hidden.txt'),
        HIDDEN_CONTENTS=str(ROOT / 'content/hidden_contents.txt'))
    tex = (LATEX / 'learnadacorecom.tex').read_text(encoding='utf-8')
    hashes = re.findall(r'^MD5: ([a-f0-9]{32})\n\\end\{sphinxVerbatim\}', tex, re.M)
    if Counter(hashes) != Counter(k.rsplit('/', 1)[1] for k in results):
        raise ValueError('PDF examples differ from ZIP contents')
    for name, label in [('run', 'Результат выполнения'), ('build', 'Вывод при сборке')]:
        if tex.count(r'\textbf{' + label + '}') != sum(name in d for d in results.values()):
            raise ValueError('Incomplete ' + name + ' transcripts')
    run('latexmk', '-xelatex', '-interaction=nonstopmode', '-halt-on-error',
        'learnadacorecom.tex', cwd=LATEX)
    log = (LATEX / 'learnadacorecom.log').read_text(encoding='utf-8', errors='replace')
    if re.search(r'Missing character:|undefined references|^! |multiply defined|Overfull \\hbox', log, re.M):
        raise RuntimeError('Check ' + str(LATEX / 'learnadacorecom.log'))
    PDF.write_bytes((LATEX / 'learnadacorecom.pdf').read_bytes())
    print(PDF, ZIP, sep='\n')


if __name__ == '__main__':
    data = examples()
    if '--examples-only' not in sys.argv:
        build(data)
