"""Regression checks for the project identifiers printed in the Russian PDF."""

import importlib.util
from pathlib import Path
import unittest


spec = importlib.util.spec_from_file_location(
    'build_ru', Path(__file__).resolve().parents[1] / 'build-ru.py')
build_ru = importlib.util.module_from_spec(spec)
spec.loader.exec_module(build_ru)


class LatexReferencesTest(unittest.TestCase):
    digest = '64f14bd0a7e390e4162ef86b64196cb6'
    project = 'Courses.Intro_To_Ada.Records.Record_Component_Renaming'

    def example(self, project):
        return 'Проект: ' + project + '\nMD5: ' + self.digest + '\n' + r'\end{sphinxVerbatim}' + '\n'

    def test_sphinx_literal_escaping(self):
        for escaped in (self.project, self.project.replace('_', r'\PYGZus{}'),
                        self.project.replace('_', r'\_')):
            with self.subTest(escaped=escaped):
                build_ru.check_latex_references(
                    self.example(escaped), {self.project + '/' + self.digest: {}})

    def test_same_md5_wrong_project_is_rejected(self):
        with self.assertRaises(ValueError):
            build_ru.check_latex_references(
                self.example(self.project.replace('.Records.', '.Arrays.')),
                {self.project + '/' + self.digest: {}})

    def test_duplicate_reference_is_rejected(self):
        with self.assertRaises(ValueError):
            build_ru.check_latex_references(
                self.example(self.project) * 2, {self.project + '/' + self.digest: {}})

    def test_different_projects_may_have_same_digest(self):
        other = 'Courses.Intro_To_Ada.Records.Other_Example'
        build_ru.check_latex_references(
            self.example(self.project) + self.example(other),
            {self.project + '/' + self.digest: {}, other + '/' + self.digest: {}})

    def test_unpaired_hash_is_rejected(self):
        with self.assertRaises(ValueError):
            build_ru.check_latex_references(
                self.example(self.project) + 'MD5: ' + self.digest + '\n' + r'\end{sphinxVerbatim}',
                {self.project + '/' + self.digest: {}})


if __name__ == '__main__':
    unittest.main()
