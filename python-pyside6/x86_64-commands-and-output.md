# python-pyside6 · x86_64 · Record some test commands, actual outputs and results

**Installed tests** · With `-DINSTALL_TESTS=ON`, PySide6 installs 37 additional Shiboken and API Extractor programs and requires `gcc-c++` and `python3dist(shiboken6)`.

| Arch | `%bcond tests` | Entries | Cases | Passed | Skipped | Failed |
|---|---|---:|---:|---:|---:|---:|
| x86_64 | 0 (off) | 1 | 1 | 0 | 0 | 1 |
| x86_64 | 1 (on) | 38 | 319 | 318 | 0 | 1 |
| riscv64 | 0 (off) | 1 | 1 | 0 | 0 | 1 |
| riscv64 | 1 (on) | 38 | 319 | 318 | 0 | 1 |

All 37 additional programs passed. The existing `qtpy2cpp` test failed with both settings because Python lacks `ast.NameConstant`. Qt reported an expected assertion failure in `testTable(testBrokenTable)` and counted the case as passed.

<a id="x86_64-off"></a>

# Tests OFF

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "QT_QPA_PLATFORM": "offscreen"
  }
}
```

</details>

<a id="off-1"></a>

## 1. test_qtpy2cpp.py · 1 failed

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

<details>
<summary>Command output · exit 1 · trailing spaces trimmed</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/OFF/results/entry-00000.log`

```text
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.0.3, pluggy-1.6.0 -- /usr/sbin/python3
cachedir: /tmp/tester/pytest-cache
rootdir: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests
collecting ... collected 1 item

../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples FAILED [100%]

=================================== FAILURES ===================================
________________________________ test_examples _________________________________

    def test_examples():
        dir = Path(__file__).resolve().parent
        tool = dir.parents[1] / "qtpy2cpp.py"
        assert tool.is_file
        for test_file in (dir / "baseline").glob("*.py"):
            assert test_file.is_file
            expected_file = test_file.parent / (test_file.stem + ".cpp")
            if expected_file.is_file():
                actual_code = run_converter(tool, test_file)
                assert actual_code
                expected_code = expected_file.read_text()
                # Strip the license
                code_start = expected_code.find("// Converted from")
                assert code_start != -1
                expected_code = expected_code[code_start:]

                if actual_code != expected_code:
                    diff_code(actual_code, expected_file)
>               assert actual_code == expected_code
E               assert "// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n\n// module 'ast' has no attribute 'NameConstant'\n" == '// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n    Window(QWidget * parent = nullptr)\n    {\n        super()->__init__(parent);\n    }\n\n    void paintEvent(QPaintEvent * e)\n    {\n        paint("bla");\n    }\n\n    void paint(const QString & what, color = Qt::blue)\n    {\n        { // Converted from context manager\n            p = QPainter();\n            p->setPen(QColor(color));\n            rect = rect();\n            w = rect->width();\n            h = rect->height();\n            p->drawLine(0, 0, w, h);\n            p->drawLine(0, h, w, 0);\n            p->drawText(rect->center(), what);\n        }\n    }\n\n    void sum()\n    {\n        values = {1, 2, 3};\n        result = 0;\n        for (v: values) {\n            result += v\n        }\n        return result;\n    }\n};\n\nint main(int argc, char *argv[])\n{\n    QApplication app(sys->argv);\n    window = Window();\n    auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);\n    sc->activated->connect(window->close);\n    window->setWindowTitle("Test");\n    window->show();\n    sys->exit(app.exec());\n    return 0;\n}\n'
E
E                   // Converted from basic_test.py
E                   #include <QtCore/Qt>
E                   #include <QtGui/QColor>
E                   #include <QtGui/QPainter>
E                   #include <QtGui/QPaintEvent>
E                   #include <QtGui/QShortcut>
E                   #include <QtWidgets/QApplication>
E                   #include <QtWidgets/QWidget>
E
E                   class Window : public QWidget
E                   {
E                   public:
E
E                 -     Window(QWidget * parent = nullptr)
E                 -     {
E                 -         super()->__init__(parent);
E                 -     }
E
E                 + // module 'ast' has no attribute 'NameConstant'
E                 -     void paintEvent(QPaintEvent * e)
E                 -     {
E                 -         paint("bla");
E                 -     }
E                 -
E                 -     void paint(const QString & what, color = Qt::blue)
E                 -     {
E                 -         { // Converted from context manager
E                 -             p = QPainter();
E                 -             p->setPen(QColor(color));
E                 -             rect = rect();
E                 -             w = rect->width();
E                 -             h = rect->height();
E                 -             p->drawLine(0, 0, w, h);
E                 -             p->drawLine(0, h, w, 0);
E                 -             p->drawText(rect->center(), what);
E                 -         }
E                 -     }
E                 -
E                 -     void sum()
E                 -     {
E                 -         values = {1, 2, 3};
E                 -         result = 0;
E                 -         for (v: values) {
E                 -             result += v
E                 -         }
E                 -         return result;
E                 -     }
E                 - };
E                 -
E                 - int main(int argc, char *argv[])
E                 - {
E                 -     QApplication app(sys->argv);
E                 -     window = Window();
E                 -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
E                 -     sc->activated->connect(window->close);
E                 -     window->setWindowTitle("Test");
E                 -     window->show();
E                 -     sys->exit(app.exec());
E                 -     return 0;
E                 - }

/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py:53: AssertionError
----------------------------- Captured stdout call -----------------------------
--- /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp	2026-10-01 15:02:02.000000000 +0000
+++ /tmp/tmpmoiowq13.cpp	2026-12-31 04:48:21.079206382 +0000
@@ -1,6 +1,3 @@
-// Copyright (C) 2022 The Qt Company Ltd.
-// SPDX-License-Identifier: LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
-
 // Converted from basic_test.py
 #include <QtCore/Qt>
 #include <QtGui/QColor>
@@ -14,49 +11,5 @@
 {
 public:

-    Window(QWidget * parent = nullptr)
-    {
-        super()->__init__(parent);
-    }
-
-    void paintEvent(QPaintEvent * e)
-    {
-        paint("bla");
-    }
-
-    void paint(const QString & what, color = Qt::blue)
-    {
-        { // Converted from context manager
-            p = QPainter();
-            p->setPen(QColor(color));
-            rect = rect();
-            w = rect->width();
-            h = rect->height();
-            p->drawLine(0, 0, w, h);
-            p->drawLine(0, h, w, 0);
-            p->drawText(rect->center(), what);
-        }
-    }

-    void sum()
-    {
-        values = {1, 2, 3};
-        result = 0;
-        for (v: values) {
-            result += v
-        }
-        return result;
-    }
-};
-
-int main(int argc, char *argv[])
-{
-    QApplication app(sys->argv);
-    window = Window();
-    auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
-    sc->activated->connect(window->close);
-    window->setWindowTitle("Test");
-    window->show();
-    sys->exit(app.exec());
-    return 0;
-}
+// module 'ast' has no attribute 'NameConstant'
----------------------------- Captured stderr call -----------------------------
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/visitor.py:85: UserWarning: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py:-1: Error "module 'ast' has no attribute 'NameConstant'"
  warnings.warn(message)
=========================== short test summary info ============================
FAILED ../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples - assert "// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n\n// module 'ast' has no attribute 'NameConstant'\n" == '// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n    Window(QWidget * parent = nullptr)\n    {\n        super()->__init__(parent);\n    }\n\n    void paintEvent(QPaintEvent * e)\n    {\n        paint("bla");\n    }\n\n    void paint(const QString & what, color = Qt::blue)\n    {\n        { // Converted from context manager\n            p = QPainter();\n            p->setPen(QColor(color));\n            rect = rect();\n            w = rect->width();\n            h = rect->height();\n            p->drawLine(0, 0, w, h);\n            p->drawLine(0, h, w, 0);\n            p->drawText(rect->center(), what);\n        }\n    }\n\n    void sum()\n    {\n        values = {1, 2, 3};\n        result = 0;\n        for (v: values) {\n            result += v\n        }\n        return result;\n    }\n};\n\nint main(int argc, char *argv[])\n{\n    QApplication app(sys->argv);\n    window = Window();\n    auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);\n    sc->activated->connect(window->close);\n    window->setWindowTitle("Test");\n    window->show();\n    sys->exit(app.exec());\n    return 0;\n}\n'

    // Converted from basic_test.py
    #include <QtCore/Qt>
    #include <QtGui/QColor>
    #include <QtGui/QPainter>
    #include <QtGui/QPaintEvent>
    #include <QtGui/QShortcut>
    #include <QtWidgets/QApplication>
    #include <QtWidgets/QWidget>

    class Window : public QWidget
    {
    public:

  -     Window(QWidget * parent = nullptr)
  -     {
  -         super()->__init__(parent);
  -     }

  + // module 'ast' has no attribute 'NameConstant'
  -     void paintEvent(QPaintEvent * e)
  -     {
  -         paint("bla");
  -     }
  -
  -     void paint(const QString & what, color = Qt::blue)
  -     {
  -         { // Converted from context manager
  -             p = QPainter();
  -             p->setPen(QColor(color));
  -             rect = rect();
  -             w = rect->width();
  -             h = rect->height();
  -             p->drawLine(0, 0, w, h);
  -             p->drawLine(0, h, w, 0);
  -             p->drawText(rect->center(), what);
  -         }
  -     }
  -
  -     void sum()
  -     {
  -         values = {1, 2, 3};
  -         result = 0;
  -         for (v: values) {
  -             result += v
  -         }
  -         return result;
  -     }
  - };
  -
  - int main(int argc, char *argv[])
  - {
  -     QApplication app(sys->argv);
  -     window = Window();
  -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
  -     sc->activated->connect(window->close);
  -     window->setWindowTitle("Test");
  -     window->show();
  -     sys->exit(app.exec());
  -     return 0;
  - }
============================== 1 failed in 0.15s ===============================
```

</details>

The converter references `ast.NameConstant`, which the installed Python runtime does not provide.

| Case | Result |
|---|---|
| `../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples` | FAIL |

<a id="x86_64-on"></a>

# Tests ON

<details>
<summary>Run settings</summary>

```json
{
  "environment": {
    "QT_QPA_PLATFORM": "offscreen"
  }
}
```

</details>

<a id="on-1"></a>

## 1. test_qtpy2cpp.py · 1 failed

```sh
python3 -m pytest -vv -o cache_dir=/tmp/tester/pytest-cache /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py
```

<details>
<summary>Command output · exit 1 · trailing spaces trimmed</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00000.log`

```text
============================= test session starts ==============================
platform linux -- Python 3.15.2, pytest-9.0.3, pluggy-1.6.0 -- /usr/sbin/python3
cachedir: /tmp/tester/pytest-cache
rootdir: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests
collecting ... collected 1 item

../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples FAILED [100%]

=================================== FAILURES ===================================
________________________________ test_examples _________________________________

    def test_examples():
        dir = Path(__file__).resolve().parent
        tool = dir.parents[1] / "qtpy2cpp.py"
        assert tool.is_file
        for test_file in (dir / "baseline").glob("*.py"):
            assert test_file.is_file
            expected_file = test_file.parent / (test_file.stem + ".cpp")
            if expected_file.is_file():
                actual_code = run_converter(tool, test_file)
                assert actual_code
                expected_code = expected_file.read_text()
                # Strip the license
                code_start = expected_code.find("// Converted from")
                assert code_start != -1
                expected_code = expected_code[code_start:]

                if actual_code != expected_code:
                    diff_code(actual_code, expected_file)
>               assert actual_code == expected_code
E               assert "// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n\n// module 'ast' has no attribute 'NameConstant'\n" == '// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n    Window(QWidget * parent = nullptr)\n    {\n        super()->__init__(parent);\n    }\n\n    void paintEvent(QPaintEvent * e)\n    {\n        paint("bla");\n    }\n\n    void paint(const QString & what, color = Qt::blue)\n    {\n        { // Converted from context manager\n            p = QPainter();\n            p->setPen(QColor(color));\n            rect = rect();\n            w = rect->width();\n            h = rect->height();\n            p->drawLine(0, 0, w, h);\n            p->drawLine(0, h, w, 0);\n            p->drawText(rect->center(), what);\n        }\n    }\n\n    void sum()\n    {\n        values = {1, 2, 3};\n        result = 0;\n        for (v: values) {\n            result += v\n        }\n        return result;\n    }\n};\n\nint main(int argc, char *argv[])\n{\n    QApplication app(sys->argv);\n    window = Window();\n    auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);\n    sc->activated->connect(window->close);\n    window->setWindowTitle("Test");\n    window->show();\n    sys->exit(app.exec());\n    return 0;\n}\n'
E
E                   // Converted from basic_test.py
E                   #include <QtCore/Qt>
E                   #include <QtGui/QColor>
E                   #include <QtGui/QPainter>
E                   #include <QtGui/QPaintEvent>
E                   #include <QtGui/QShortcut>
E                   #include <QtWidgets/QApplication>
E                   #include <QtWidgets/QWidget>
E
E                   class Window : public QWidget
E                   {
E                   public:
E
E                 -     Window(QWidget * parent = nullptr)
E                 -     {
E                 -         super()->__init__(parent);
E                 -     }
E
E                 + // module 'ast' has no attribute 'NameConstant'
E                 -     void paintEvent(QPaintEvent * e)
E                 -     {
E                 -         paint("bla");
E                 -     }
E                 -
E                 -     void paint(const QString & what, color = Qt::blue)
E                 -     {
E                 -         { // Converted from context manager
E                 -             p = QPainter();
E                 -             p->setPen(QColor(color));
E                 -             rect = rect();
E                 -             w = rect->width();
E                 -             h = rect->height();
E                 -             p->drawLine(0, 0, w, h);
E                 -             p->drawLine(0, h, w, 0);
E                 -             p->drawText(rect->center(), what);
E                 -         }
E                 -     }
E                 -
E                 -     void sum()
E                 -     {
E                 -         values = {1, 2, 3};
E                 -         result = 0;
E                 -         for (v: values) {
E                 -             result += v
E                 -         }
E                 -         return result;
E                 -     }
E                 - };
E                 -
E                 - int main(int argc, char *argv[])
E                 - {
E                 -     QApplication app(sys->argv);
E                 -     window = Window();
E                 -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
E                 -     sc->activated->connect(window->close);
E                 -     window->setWindowTitle("Test");
E                 -     window->show();
E                 -     sys->exit(app.exec());
E                 -     return 0;
E                 - }

/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py:53: AssertionError
----------------------------- Captured stdout call -----------------------------
--- /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.cpp	2026-10-01 15:02:02.000000000 +0000
+++ /tmp/tmpg55pwiny.cpp	2026-12-31 03:21:35.803271396 +0000
@@ -1,6 +1,3 @@
-// Copyright (C) 2022 The Qt Company Ltd.
-// SPDX-License-Identifier: LicenseRef-Qt-Commercial OR GPL-3.0-only WITH Qt-GPL-exception-1.0
-
 // Converted from basic_test.py
 #include <QtCore/Qt>
 #include <QtGui/QColor>
@@ -14,49 +11,5 @@
 {
 public:

-    Window(QWidget * parent = nullptr)
-    {
-        super()->__init__(parent);
-    }
-
-    void paintEvent(QPaintEvent * e)
-    {
-        paint("bla");
-    }
-
-    void paint(const QString & what, color = Qt::blue)
-    {
-        { // Converted from context manager
-            p = QPainter();
-            p->setPen(QColor(color));
-            rect = rect();
-            w = rect->width();
-            h = rect->height();
-            p->drawLine(0, 0, w, h);
-            p->drawLine(0, h, w, 0);
-            p->drawText(rect->center(), what);
-        }
-    }

-    void sum()
-    {
-        values = {1, 2, 3};
-        result = 0;
-        for (v: values) {
-            result += v
-        }
-        return result;
-    }
-};
-
-int main(int argc, char *argv[])
-{
-    QApplication app(sys->argv);
-    window = Window();
-    auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
-    sc->activated->connect(window->close);
-    window->setWindowTitle("Test");
-    window->show();
-    sys->exit(app.exec());
-    return 0;
-}
+// module 'ast' has no attribute 'NameConstant'
----------------------------- Captured stderr call -----------------------------
/usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/visitor.py:85: UserWarning: /usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/baseline/basic_test.py:-1: Error "module 'ast' has no attribute 'NameConstant'"
  warnings.warn(message)
=========================== short test summary info ============================
FAILED ../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples - assert "// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n\n// module 'ast' has no attribute 'NameConstant'\n" == '// Converted from basic_test.py\n#include <QtCore/Qt>\n#include <QtGui/QColor>\n#include <QtGui/QPainter>\n#include <QtGui/QPaintEvent>\n#include <QtGui/QShortcut>\n#include <QtWidgets/QApplication>\n#include <QtWidgets/QWidget>\n\nclass Window : public QWidget\n{\npublic:\n\n    Window(QWidget * parent = nullptr)\n    {\n        super()->__init__(parent);\n    }\n\n    void paintEvent(QPaintEvent * e)\n    {\n        paint("bla");\n    }\n\n    void paint(const QString & what, color = Qt::blue)\n    {\n        { // Converted from context manager\n            p = QPainter();\n            p->setPen(QColor(color));\n            rect = rect();\n            w = rect->width();\n            h = rect->height();\n            p->drawLine(0, 0, w, h);\n            p->drawLine(0, h, w, 0);\n            p->drawText(rect->center(), what);\n        }\n    }\n\n    void sum()\n    {\n        values = {1, 2, 3};\n        result = 0;\n        for (v: values) {\n            result += v\n        }\n        return result;\n    }\n};\n\nint main(int argc, char *argv[])\n{\n    QApplication app(sys->argv);\n    window = Window();\n    auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);\n    sc->activated->connect(window->close);\n    window->setWindowTitle("Test");\n    window->show();\n    sys->exit(app.exec());\n    return 0;\n}\n'

    // Converted from basic_test.py
    #include <QtCore/Qt>
    #include <QtGui/QColor>
    #include <QtGui/QPainter>
    #include <QtGui/QPaintEvent>
    #include <QtGui/QShortcut>
    #include <QtWidgets/QApplication>
    #include <QtWidgets/QWidget>

    class Window : public QWidget
    {
    public:

  -     Window(QWidget * parent = nullptr)
  -     {
  -         super()->__init__(parent);
  -     }

  + // module 'ast' has no attribute 'NameConstant'
  -     void paintEvent(QPaintEvent * e)
  -     {
  -         paint("bla");
  -     }
  -
  -     void paint(const QString & what, color = Qt::blue)
  -     {
  -         { // Converted from context manager
  -             p = QPainter();
  -             p->setPen(QColor(color));
  -             rect = rect();
  -             w = rect->width();
  -             h = rect->height();
  -             p->drawLine(0, 0, w, h);
  -             p->drawLine(0, h, w, 0);
  -             p->drawText(rect->center(), what);
  -         }
  -     }
  -
  -     void sum()
  -     {
  -         values = {1, 2, 3};
  -         result = 0;
  -         for (v: values) {
  -             result += v
  -         }
  -         return result;
  -     }
  - };
  -
  - int main(int argc, char *argv[])
  - {
  -     QApplication app(sys->argv);
  -     window = Window();
  -     auto *sc = new QShortcut((Qt::CTRL | Qt::Key_Q), window);
  -     sc->activated->connect(window->close);
  -     window->setWindowTitle("Test");
  -     window->show();
  -     sys->exit(app.exec());
  -     return 0;
  - }
============================== 1 failed in 0.17s ===============================
```

</details>

The converter references `ast.NameConstant`, which the installed Python runtime does not provide.

| Case | Result |
|---|---|
| `../../usr/lib/python3.15/site-packages/PySide6/scripts/qtpy2cpp_lib/tests/test_qtpy2cpp.py::test_examples` | FAIL |

<a id="on-2"></a>

## 2. testabstractmetaclass · 31 passed

```sh
/usr/share/apiextractor/tests/testabstractmetaclass
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestAbstractMetaClass *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestAbstractMetaClass::initTestCase()
QINFO  : TestAbstractMetaClass::testClassName() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassName()
QINFO  : TestAbstractMetaClass::testClassNameUnderNamespace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassNameUnderNamespace()
QINFO  : TestAbstractMetaClass::testVirtualMethods() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualMethods()
QINFO  : TestAbstractMetaClass::testVirtualBase() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testVirtualBase()
QINFO  : TestAbstractMetaClass::testDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testDefaultValues()
QINFO  : TestAbstractMetaClass::testModifiedDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testModifiedDefaultValues()
QINFO  : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()
QINFO  : TestAbstractMetaClass::testForwardDeclaredInnerClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testForwardDeclaredInnerClass()
QINFO  : TestAbstractMetaClass::testSpecialFunctions() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testSpecialFunctions()
QINFO  : TestAbstractMetaClass::testClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testClassInheritedDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassInheritedDefaultConstructors()
QINFO  : TestAbstractMetaClass::testAbstractClassDefaultConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testAbstractClassDefaultConstructors()
QINFO  : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()
QINFO  : TestAbstractMetaClass::testValueConstructors(implicit copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(implicit copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(old style - private copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(old style - private copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(deleted copy/default) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(deleted copy/default)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted assignment) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)
QINFO  : TestAbstractMetaClass::testValueConstructors(assignment from other type) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(assignment from other type)
QINFO  : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)
QINFO  : TestAbstractMetaClass::testIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testIsPolymorphic()
QINFO  : TestAbstractMetaClass::testClassTypedefedBaseClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testClassTypedefedBaseClass()
QINFO  : TestAbstractMetaClass::testFreeOperators(free) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free)
QINFO  : TestAbstractMetaClass::testFreeOperators(free-friend-declared) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(free-friend-declared)
QINFO  : TestAbstractMetaClass::testFreeOperators(hidden friend) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testFreeOperators(hidden friend)
QINFO  : TestAbstractMetaClass::testUsingMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingMembers()
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(simple) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(simple)
QINFO  : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)
QINFO  : TestAbstractMetaClass::testGenerateFunctions() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaClass::testGenerateFunctions()
PASS   : TestAbstractMetaClass::cleanupTestCase()
Totals: 31 passed, 0 failed, 0 skipped, 0 blacklisted, 1331ms
********* Finished testing of TestAbstractMetaClass *********
```

</details>

| Case | Result |
|---|---|
| `TestAbstractMetaClass::initTestCase()` | PASS |
| `TestAbstractMetaClass::testClassName()` | PASS |
| `TestAbstractMetaClass::testClassNameUnderNamespace()` | PASS |
| `TestAbstractMetaClass::testVirtualMethods()` | PASS |
| `TestAbstractMetaClass::testVirtualBase()` | PASS |
| `TestAbstractMetaClass::testDefaultValues()` | PASS |
| `TestAbstractMetaClass::testModifiedDefaultValues()` | PASS |
| `TestAbstractMetaClass::testInnerClassOfAPolymorphicOne()` | PASS |
| `TestAbstractMetaClass::testForwardDeclaredInnerClass()` | PASS |
| `TestAbstractMetaClass::testSpecialFunctions()` | PASS |
| `TestAbstractMetaClass::testClassDefaultConstructors()` | PASS |
| `TestAbstractMetaClass::testClassInheritedDefaultConstructors()` | PASS |
| `TestAbstractMetaClass::testAbstractClassDefaultConstructors()` | PASS |
| `TestAbstractMetaClass::testObjectTypesMustNotHaveCopyConstructors()` | PASS |
| `TestAbstractMetaClass::testValueConstructors(implicit copy/default)` | PASS |
| `TestAbstractMetaClass::testValueConstructors(old style - private copy/default)` | PASS |
| `TestAbstractMetaClass::testValueConstructors(deleted copy/default)` | PASS |
| `TestAbstractMetaClass::testValueConstructors(default/deleted assignment)` | PASS |
| `TestAbstractMetaClass::testValueConstructors(default/deleted move assignment)` | PASS |
| `TestAbstractMetaClass::testValueConstructors(assignment from other type)` | PASS |
| `TestAbstractMetaClass::testValueConstructors(param-constructor, deleted move)` | PASS |
| `TestAbstractMetaClass::testIsPolymorphic()` | PASS |
| `TestAbstractMetaClass::testClassTypedefedBaseClass()` | PASS |
| `TestAbstractMetaClass::testFreeOperators(free)` | PASS |
| `TestAbstractMetaClass::testFreeOperators(free-friend-declared)` | PASS |
| `TestAbstractMetaClass::testFreeOperators(hidden friend)` | PASS |
| `TestAbstractMetaClass::testUsingMembers()` | PASS |
| `TestAbstractMetaClass::testUsingTemplateMembers(simple)` | PASS |
| `TestAbstractMetaClass::testUsingTemplateMembers(with-template-params)` | PASS |
| `TestAbstractMetaClass::testGenerateFunctions()` | PASS |
| `TestAbstractMetaClass::cleanupTestCase()` | PASS |

<a id="on-3"></a>

## 3. testabstractmetatype · 15 passed

```sh
/usr/share/apiextractor/tests/testabstractmetatype
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00002.log`

```text
********* Start testing of TestAbstractMetaType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestAbstractMetaType::initTestCase()
PASS   : TestAbstractMetaType::parsing(primitive)
PASS   : TestAbstractMetaType::parsing(ref)
PASS   : TestAbstractMetaType::parsing(pointer)
PASS   : TestAbstractMetaType::parsing(const ref)
PASS   : TestAbstractMetaType::parsing(const pointer)
PASS   : TestAbstractMetaType::parsing(const pointer const)
QINFO  : TestAbstractMetaType::testConstCharPtrType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testConstCharPtrType()
QINFO  : TestAbstractMetaType::testCharType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testCharType()
QINFO  : TestAbstractMetaType::testTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAbstractMetaType::testTypedef() qt.shiboken: Base class 'B' of class 'C' not found in the type system for setting up inheritance.
PASS   : TestAbstractMetaType::testTypedef()
QINFO  : TestAbstractMetaType::testTypedefWithTemplates() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testTypedefWithTemplates()
QINFO  : TestAbstractMetaType::testApiVersionSupported() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [51ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [51ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [51ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [51ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in typesystem (64).             [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [51ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestAbstractMetaType::testApiVersionSupported()
QINFO  : TestAbstractMetaType::testApiVersionNotSupported() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testApiVersionNotSupported()
QINFO  : TestAbstractMetaType::testObjectTypeUsedAsValue() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAbstractMetaType::testObjectTypeUsedAsValue()
PASS   : TestAbstractMetaType::cleanupTestCase()
Totals: 15 passed, 0 failed, 0 skipped, 0 blacklisted, 303ms
********* Finished testing of TestAbstractMetaType *********
```

</details>

| Case | Result |
|---|---|
| `TestAbstractMetaType::initTestCase()` | PASS |
| `TestAbstractMetaType::parsing(primitive)` | PASS |
| `TestAbstractMetaType::parsing(ref)` | PASS |
| `TestAbstractMetaType::parsing(pointer)` | PASS |
| `TestAbstractMetaType::parsing(const ref)` | PASS |
| `TestAbstractMetaType::parsing(const pointer)` | PASS |
| `TestAbstractMetaType::parsing(const pointer const)` | PASS |
| `TestAbstractMetaType::testConstCharPtrType()` | PASS |
| `TestAbstractMetaType::testCharType()` | PASS |
| `TestAbstractMetaType::testTypedef()` | PASS |
| `TestAbstractMetaType::testTypedefWithTemplates()` | PASS |
| `TestAbstractMetaType::testApiVersionSupported()` | PASS |
| `TestAbstractMetaType::testApiVersionNotSupported()` | PASS |
| `TestAbstractMetaType::testObjectTypeUsedAsValue()` | PASS |
| `TestAbstractMetaType::cleanupTestCase()` | PASS |

<a id="on-4"></a>

## 4. testaddfunction · 21 passed

```sh
/usr/share/apiextractor/tests/testaddfunction
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestAddFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestAddFunction::initTestCase()
PASS   : TestAddFunction::testParsingFuncNameAndConstness()
QINFO  : TestAddFunction::testAddFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunction()
QINFO  : TestAddFunction::testAddFunctionConstructor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionConstructor()
QINFO  : TestAddFunction::testAddFunctionTagDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionTagDefaultValues()
QINFO  : TestAddFunction::testAddFunctionCodeSnippets() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionCodeSnippets()
QINFO  : TestAddFunction::testAddFunctionWithoutParenteses() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithoutParenteses()
QINFO  : TestAddFunction::testAddFunctionWithDefaultArgs() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithDefaultArgs()
QINFO  : TestAddFunction::testAddFunctionAtModuleLevel() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionAtModuleLevel()
QINFO  : TestAddFunction::testAddFunctionWithVarargs() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithVarargs()
QINFO  : TestAddFunction::testAddStaticFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddStaticFunction()
QINFO  : TestAddFunction::testAddGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddGlobalFunction()
QINFO  : TestAddFunction::testAddFunctionWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithApiVersion()
QINFO  : TestAddFunction::testModifyAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testModifyAddedFunction()
QINFO  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestAddFunction::testAddFunctionOnTypedef() qt.shiboken: template baseclass 'Foo<int>' of 'FooInt' is not known
PASS   : TestAddFunction::testAddFunctionOnTypedef()
QINFO  : TestAddFunction::testAddFunctionWithTemplateArg() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestAddFunction::testAddFunctionWithTemplateArg()
PASS   : TestAddFunction::testAddFunctionTypeParser(empty)
PASS   : TestAddFunction::testAddFunctionTypeParser(1-arg)
PASS   : TestAddFunction::testAddFunctionTypeParser(2-args)
PASS   : TestAddFunction::testAddFunctionTypeParser(template-var_args)
PASS   : TestAddFunction::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 584ms
********* Finished testing of TestAddFunction *********
```

</details>

| Case | Result |
|---|---|
| `TestAddFunction::initTestCase()` | PASS |
| `TestAddFunction::testParsingFuncNameAndConstness()` | PASS |
| `TestAddFunction::testAddFunction()` | PASS |
| `TestAddFunction::testAddFunctionConstructor()` | PASS |
| `TestAddFunction::testAddFunctionTagDefaultValues()` | PASS |
| `TestAddFunction::testAddFunctionCodeSnippets()` | PASS |
| `TestAddFunction::testAddFunctionWithoutParenteses()` | PASS |
| `TestAddFunction::testAddFunctionWithDefaultArgs()` | PASS |
| `TestAddFunction::testAddFunctionAtModuleLevel()` | PASS |
| `TestAddFunction::testAddFunctionWithVarargs()` | PASS |
| `TestAddFunction::testAddStaticFunction()` | PASS |
| `TestAddFunction::testAddGlobalFunction()` | PASS |
| `TestAddFunction::testAddFunctionWithApiVersion()` | PASS |
| `TestAddFunction::testModifyAddedFunction()` | PASS |
| `TestAddFunction::testAddFunctionOnTypedef()` | PASS |
| `TestAddFunction::testAddFunctionWithTemplateArg()` | PASS |
| `TestAddFunction::testAddFunctionTypeParser(empty)` | PASS |
| `TestAddFunction::testAddFunctionTypeParser(1-arg)` | PASS |
| `TestAddFunction::testAddFunctionTypeParser(2-args)` | PASS |
| `TestAddFunction::testAddFunctionTypeParser(template-var_args)` | PASS |
| `TestAddFunction::cleanupTestCase()` | PASS |

<a id="on-5"></a>

## 5. testarrayargument · 6 passed

```sh
/usr/share/apiextractor/tests/testarrayargument
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00004.log`

```text
********* Start testing of TestArrayArgument *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestArrayArgument::initTestCase()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [52ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [52ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [52ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [52ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [52ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [52ms] Checked for inconsistencies in typesystem (65).             [\x1b[0;32mOK\x1b[0m]
   [52ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [52ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()
QINFO  : TestArrayArgument::testArraySignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [47ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [47ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [50ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [50ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [50ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [50ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [50ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [50ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestArrayArgument::testArraySignature()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [44ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [44ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in typesystem (65).             [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [44ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()
QINFO  : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (1).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (65).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()
PASS   : TestArrayArgument::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 194ms
********* Finished testing of TestArrayArgument *********
```

</details>

| Case | Result |
|---|---|
| `TestArrayArgument::initTestCase()` | PASS |
| `TestArrayArgument::testArrayArgumentWithSizeDefinedByInteger()` | PASS |
| `TestArrayArgument::testArraySignature()` | PASS |
| `TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValue()` | PASS |
| `TestArrayArgument::testArrayArgumentWithSizeDefinedByEnumValueFromGlobalEnum()` | PASS |
| `TestArrayArgument::cleanupTestCase()` | PASS |

<a id="on-6"></a>

## 6. testclangparser · 14 passed

```sh
/usr/share/apiextractor/tests/testclangparser
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestClangParser *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestClangParser::initTestCase()
PASS   : TestClangParser::testClangTypeParsing(list)
PASS   : TestClangParser::testClangTypeParsing(mapData)
PASS   : TestClangParser::testClangTypeParsing(fail)
QINFO  : TestClangParser::testFunctionPointers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestClangParser::testFunctionPointers()
PASS   : TestClangParser::testParseTriplet(Invalid)
PASS   : TestClangParser::testParseTriplet(Linux)
PASS   : TestClangParser::testParseTriplet(Poky Linux)
PASS   : TestClangParser::testParseTriplet(WindowsArm)
PASS   : TestClangParser::testParseTriplet(Apple)
PASS   : TestClangParser::testParseTriplet(AndroidArm32)
PASS   : TestClangParser::testParseTriplet(AndroidArm64)
PASS   : TestClangParser::testParseTriplet(iOS)
PASS   : TestClangParser::cleanupTestCase()
Totals: 14 passed, 0 failed, 0 skipped, 0 blacklisted, 65ms
********* Finished testing of TestClangParser *********
```

</details>

| Case | Result |
|---|---|
| `TestClangParser::initTestCase()` | PASS |
| `TestClangParser::testClangTypeParsing(list)` | PASS |
| `TestClangParser::testClangTypeParsing(mapData)` | PASS |
| `TestClangParser::testClangTypeParsing(fail)` | PASS |
| `TestClangParser::testFunctionPointers()` | PASS |
| `TestClangParser::testParseTriplet(Invalid)` | PASS |
| `TestClangParser::testParseTriplet(Linux)` | PASS |
| `TestClangParser::testParseTriplet(Poky Linux)` | PASS |
| `TestClangParser::testParseTriplet(WindowsArm)` | PASS |
| `TestClangParser::testParseTriplet(Apple)` | PASS |
| `TestClangParser::testParseTriplet(AndroidArm32)` | PASS |
| `TestClangParser::testParseTriplet(AndroidArm64)` | PASS |
| `TestClangParser::testParseTriplet(iOS)` | PASS |
| `TestClangParser::cleanupTestCase()` | PASS |

<a id="on-7"></a>

## 7. testcodeinjection · 8 passed

```sh
/usr/share/apiextractor/tests/testcodeinjection
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestCodeInjections *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestCodeInjections::initTestCase()
QWARN  : TestCodeInjections::testReadFile(utf8) Detected locale "C" with character encoding "ANSI_X3.4-1968", which is not UTF-8.
Qt depends on a UTF-8 locale, but has failed to switch to one.
If this causes problems, reconfigure your locale. See the locale(1) manual
for more information.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(utf8) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(utf8) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(utf8)
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestCodeInjections::testReadFile(snippet) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestCodeInjections::testReadFile(snippet) qt.shiboken: type 'A::B' is specified in typesystem, but not defined. This could potentially lead to compilation errors.
PASS   : TestCodeInjections::testReadFile(snippet)
QINFO  : TestCodeInjections::testInjectWithValidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithValidApiVersion()
QINFO  : TestCodeInjections::testInjectWithInvalidApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCodeInjections::testInjectWithInvalidApiVersion()
PASS   : TestCodeInjections::testTextStream()
PASS   : TestCodeInjections::testTextStreamRst()
PASS   : TestCodeInjections::cleanupTestCase()
Totals: 8 passed, 0 failed, 0 skipped, 0 blacklisted, 187ms
********* Finished testing of TestCodeInjections *********
```

</details>

| Case | Result |
|---|---|
| `TestCodeInjections::initTestCase()` | PASS |
| `TestCodeInjections::testReadFile(utf8)` | PASS |
| `TestCodeInjections::testReadFile(snippet)` | PASS |
| `TestCodeInjections::testInjectWithValidApiVersion()` | PASS |
| `TestCodeInjections::testInjectWithInvalidApiVersion()` | PASS |
| `TestCodeInjections::testTextStream()` | PASS |
| `TestCodeInjections::testTextStreamRst()` | PASS |
| `TestCodeInjections::cleanupTestCase()` | PASS |

<a id="on-8"></a>

## 8. testcontainer · 4 passed

```sh
/usr/share/apiextractor/tests/testcontainer
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestContainer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestContainer::initTestCase()
QINFO  : TestContainer::testContainerType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testContainerType()
QINFO  : TestContainer::testListOfValueType() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestContainer::testListOfValueType()
PASS   : TestContainer::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 83ms
********* Finished testing of TestContainer *********
```

</details>

| Case | Result |
|---|---|
| `TestContainer::initTestCase()` | PASS |
| `TestContainer::testContainerType()` | PASS |
| `TestContainer::testListOfValueType()` | PASS |
| `TestContainer::cleanupTestCase()` | PASS |

<a id="on-9"></a>

## 9. testconversionoperator · 7 passed

```sh
/usr/share/apiextractor/tests/testconversionoperator
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestConversionOperator *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestConversionOperator::initTestCase()
QINFO  : TestConversionOperator::testConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorOfDiscardedClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorOfDiscardedClass()
QINFO  : TestConversionOperator::testRemovedConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testRemovedConversionOperator()
QINFO  : TestConversionOperator::testConversionOperatorReturningReference() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningReference()
QINFO  : TestConversionOperator::testConversionOperatorReturningConstReference() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionOperator::testConversionOperatorReturningConstReference()
PASS   : TestConversionOperator::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 339ms
********* Finished testing of TestConversionOperator *********
```

</details>

| Case | Result |
|---|---|
| `TestConversionOperator::initTestCase()` | PASS |
| `TestConversionOperator::testConversionOperator()` | PASS |
| `TestConversionOperator::testConversionOperatorOfDiscardedClass()` | PASS |
| `TestConversionOperator::testRemovedConversionOperator()` | PASS |
| `TestConversionOperator::testConversionOperatorReturningReference()` | PASS |
| `TestConversionOperator::testConversionOperatorReturningConstReference()` | PASS |
| `TestConversionOperator::cleanupTestCase()` | PASS |

<a id="on-10"></a>

## 10. testconversionruletag · 6 passed

```sh
/usr/share/apiextractor/tests/testconversionruletag
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestConversionRuleTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestConversionRuleTag::initTestCase()
QWARN  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: Specifying conversion rules by "file" is deprecated.
QINFO  : TestConversionRuleTag::testConversionRuleTagWithFile() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithFile()
QINFO  : TestConversionRuleTag::testConversionRuleTagReplace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagReplace()
QINFO  : TestConversionRuleTag::testConversionRuleTagAdd() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagAdd()
QINFO  : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()
PASS   : TestConversionRuleTag::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 210ms
********* Finished testing of TestConversionRuleTag *********
```

</details>

| Case | Result |
|---|---|
| `TestConversionRuleTag::initTestCase()` | PASS |
| `TestConversionRuleTag::testConversionRuleTagWithFile()` | PASS |
| `TestConversionRuleTag::testConversionRuleTagReplace()` | PASS |
| `TestConversionRuleTag::testConversionRuleTagAdd()` | PASS |
| `TestConversionRuleTag::testConversionRuleTagWithInsertTemplate()` | PASS |
| `TestConversionRuleTag::cleanupTestCase()` | PASS |

<a id="on-11"></a>

## 11. testctorinformation · 4 passed

```sh
/usr/share/apiextractor/tests/testctorinformation
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestCtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestCtorInformation::initTestCase()
QINFO  : TestCtorInformation::testCtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testCtorIsPrivate()
QINFO  : TestCtorInformation::testHasNonPrivateCtor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestCtorInformation::testHasNonPrivateCtor()
PASS   : TestCtorInformation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 98ms
********* Finished testing of TestCtorInformation *********
```

</details>

| Case | Result |
|---|---|
| `TestCtorInformation::initTestCase()` | PASS |
| `TestCtorInformation::testCtorIsPrivate()` | PASS |
| `TestCtorInformation::testHasNonPrivateCtor()` | PASS |
| `TestCtorInformation::cleanupTestCase()` | PASS |

<a id="on-12"></a>

## 12. testdroptypeentries · 10 passed

```sh
/usr/share/apiextractor/tests/testdroptypeentries
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00011.log`

```text
********* Start testing of TestDropTypeEntries *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestDropTypeEntries::initTestCase()
QINFO  : TestDropTypeEntries::testDropEntries() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (4).                                  [\x1b[0;32mOK\x1b[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_ZUhgoa_main.cpp:11:	Enum 'EnumB' does not have a type entry (type systems: Foo)
   [51ms] Generated enum model (2).                                   [\x1b[0;32mOK\x1b[0m]
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_ZUhgoa_main.cpp:7:	namespace 'NamespaceA::InnerNamespaceA' does not have a type entry (type systems: Foo)
QWARN  : TestDropTypeEntries::testDropEntries() qt.shiboken: /tmp/st_ZUhgoa_main.cpp:9:	namespace 'NamespaceB' does not have a type entry (type systems: Foo)
   [51ms] Generated namespace model (2).                              [\x1b[0;32mOK\x1b[0m]
   [51ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [51ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in typesystem (66).             [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [51ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestDropTypeEntries::testDropEntries()
QINFO  : TestDropTypeEntries::testDontDropEntries() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [48ms] Generated class model (4).                                  [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated enum model (2).                                   [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated namespace model (2).                              [\x1b[0;32mOK\x1b[0m]
   [48ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [48ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [49ms] Checked for inconsistencies in typesystem (74).             [\x1b[0;32mOK\x1b[0m]
   [49ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [49ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestDropTypeEntries::testDontDropEntries()
QINFO  : TestDropTypeEntries::testDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [48ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [48ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [48ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in typesystem (60).             [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [48ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestDropTypeEntries::testDropEntryWithChildTags()
QINFO  : TestDropTypeEntries::testDontDropEntryWithChildTags() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [48ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [48ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [48ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [48ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestDropTypeEntries::testDontDropEntryWithChildTags()
PASS   : TestDropTypeEntries::testConditionalParsing(no-keywords)
PASS   : TestDropTypeEntries::testConditionalParsing(skip-nested-condition)
PASS   : TestDropTypeEntries::testConditionalParsing(both/check-not)
PASS   : TestDropTypeEntries::testEntityParsing()
PASS   : TestDropTypeEntries::cleanupTestCase()
Totals: 10 passed, 0 failed, 0 skipped, 0 blacklisted, 201ms
********* Finished testing of TestDropTypeEntries *********
```

</details>

| Case | Result |
|---|---|
| `TestDropTypeEntries::initTestCase()` | PASS |
| `TestDropTypeEntries::testDropEntries()` | PASS |
| `TestDropTypeEntries::testDontDropEntries()` | PASS |
| `TestDropTypeEntries::testDropEntryWithChildTags()` | PASS |
| `TestDropTypeEntries::testDontDropEntryWithChildTags()` | PASS |
| `TestDropTypeEntries::testConditionalParsing(no-keywords)` | PASS |
| `TestDropTypeEntries::testConditionalParsing(skip-nested-condition)` | PASS |
| `TestDropTypeEntries::testConditionalParsing(both/check-not)` | PASS |
| `TestDropTypeEntries::testEntityParsing()` | PASS |
| `TestDropTypeEntries::cleanupTestCase()` | PASS |

<a id="on-13"></a>

## 13. testdtorinformation · 7 passed

```sh
/usr/share/apiextractor/tests/testdtorinformation
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestDtorInformation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestDtorInformation::initTestCase()
QINFO  : TestDtorInformation::testDtorIsPrivate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsPrivate()
QINFO  : TestDtorInformation::testDtorIsProtected() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsProtected()
QINFO  : TestDtorInformation::testDtorIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorIsVirtual()
QINFO  : TestDtorInformation::testDtorFromBaseIsVirtual() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testDtorFromBaseIsVirtual()
QINFO  : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()
PASS   : TestDtorInformation::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 262ms
********* Finished testing of TestDtorInformation *********
```

</details>

| Case | Result |
|---|---|
| `TestDtorInformation::initTestCase()` | PASS |
| `TestDtorInformation::testDtorIsPrivate()` | PASS |
| `TestDtorInformation::testDtorIsProtected()` | PASS |
| `TestDtorInformation::testDtorIsVirtual()` | PASS |
| `TestDtorInformation::testDtorFromBaseIsVirtual()` | PASS |
| `TestDtorInformation::testClassWithVirtualDtorIsPolymorphic()` | PASS |
| `TestDtorInformation::cleanupTestCase()` | PASS |

<a id="on-14"></a>

## 14. testenum · 28 passed

```sh
/usr/share/apiextractor/tests/testenum
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00013.log`

```text
********* Start testing of TestEnum *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestEnum::initTestCase()
QINFO  : TestEnum::testEnumCppSignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestEnum::testEnumCppSignature()
QINFO  : TestEnum::testEnumWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
QWARN  : TestEnum::testEnumWithApiVersion() qt.shiboken: /tmp/st_cJTSBE_main.cpp:3:	Enum 'A::ClassEnum2' (class: A) does not have a type entry (type systems: Foo)
PASS   : TestEnum::testEnumWithApiVersion()
QINFO  : TestEnum::testAnonymousEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [50ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [50ms] Generated enum model (1).                                   [\x1b[0;32mOK\x1b[0m]
   [50ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [50ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [50ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [50ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [50ms] Checked for inconsistencies in typesystem (70).             [\x1b[0;32mOK\x1b[0m]
   [50ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [51ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testAnonymousEnum()
QINFO  : TestEnum::testGlobalEnums() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated enum model (2).                                   [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [43ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [43ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in typesystem (66).             [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testGlobalEnums()
QINFO  : TestEnum::testEnumValueFromNeighbourEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [47ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [48ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [48ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in typesystem (67).             [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [48ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testEnumValueFromNeighbourEnum()
QINFO  : TestEnum::testEnumValueFromExpression() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [51ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [51ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [51ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [51ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [51ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in typesystem (72).             [\x1b[0;32mOK\x1b[0m]
   [51ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [51ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testEnumValueFromExpression()
QINFO  : TestEnum::testPrivateEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [45ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [45ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [45ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [45ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in typesystem (67).             [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [46ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testPrivateEnum()
QINFO  : TestEnum::testTypedefEnum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [45ms] Generated enum model (1).                                   [\x1b[0;32mOK\x1b[0m]
   [45ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [45ms] Resolved typedefs (1).                                      [\x1b[0;32mOK\x1b[0m]
   [45ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in typesystem (63).             [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [45ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testTypedefEnum()
QINFO  : TestEnum::testEnumDefaultValues() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (1).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (72).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestEnum::testEnumDefaultValues(global)
PASS   : TestEnum::testEnumDefaultValues(global-int)
PASS   : TestEnum::testEnumDefaultValues(global-hex-int)
PASS   : TestEnum::testEnumDefaultValues(global-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-hex-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-qualified)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-unqualified)
PASS   : TestEnum::testEnumDefaultValues(namespace-enum-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-int)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression1)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression2)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-expression-paren)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-options-int-cast)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-cast-expression1)
PASS   : TestEnum::testEnumDefaultValues(namespace-option-cast-expression2)
PASS   : TestEnum::cleanupTestCase()
Totals: 28 passed, 0 failed, 0 skipped, 0 blacklisted, 433ms
********* Finished testing of TestEnum *********
```

</details>

| Case | Result |
|---|---|
| `TestEnum::initTestCase()` | PASS |
| `TestEnum::testEnumCppSignature()` | PASS |
| `TestEnum::testEnumWithApiVersion()` | PASS |
| `TestEnum::testAnonymousEnum()` | PASS |
| `TestEnum::testGlobalEnums()` | PASS |
| `TestEnum::testEnumValueFromNeighbourEnum()` | PASS |
| `TestEnum::testEnumValueFromExpression()` | PASS |
| `TestEnum::testPrivateEnum()` | PASS |
| `TestEnum::testTypedefEnum()` | PASS |
| `TestEnum::testEnumDefaultValues(global)` | PASS |
| `TestEnum::testEnumDefaultValues(global-int)` | PASS |
| `TestEnum::testEnumDefaultValues(global-hex-int)` | PASS |
| `TestEnum::testEnumDefaultValues(global-int-cast)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-enum-int)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-enum-hex-int)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-enum-qualified)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-enum-unqualified)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-enum-int-cast)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-int)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-expression)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-expression1)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-expression2)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-expression-paren)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-int-cast)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-options-int-cast)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-cast-expression1)` | PASS |
| `TestEnum::testEnumDefaultValues(namespace-option-cast-expression2)` | PASS |
| `TestEnum::cleanupTestCase()` | PASS |

<a id="on-15"></a>

## 15. testextrainclude · 4 passed

```sh
/usr/share/apiextractor/tests/testextrainclude
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00014.log`

```text
********* Start testing of TestExtraInclude *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestExtraInclude::initTestCase()
QINFO  : TestExtraInclude::testClassExtraInclude() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [49ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [49ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [49ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [49ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [49ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [49ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [49ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [49ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [49ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestExtraInclude::testClassExtraInclude()
QINFO  : TestExtraInclude::testGlobalExtraIncludes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [43ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [43ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestExtraInclude::testGlobalExtraIncludes()
PASS   : TestExtraInclude::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 96ms
********* Finished testing of TestExtraInclude *********
```

</details>

| Case | Result |
|---|---|
| `TestExtraInclude::initTestCase()` | PASS |
| `TestExtraInclude::testClassExtraInclude()` | PASS |
| `TestExtraInclude::testGlobalExtraIncludes()` | PASS |
| `TestExtraInclude::cleanupTestCase()` | PASS |

<a id="on-16"></a>

## 16. testfunctiontag · 5 passed

```sh
/usr/share/apiextractor/tests/testfunctiontag
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00015.log`

```text
********* Start testing of TestFunctionTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestFunctionTag::initTestCase()
QINFO  : TestFunctionTag::testFunctionTagForSpecificSignature() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [52ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [52ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [52ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [52ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [52ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [52ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [52ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [52ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [52ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestFunctionTag::testFunctionTagForSpecificSignature()
QINFO  : TestFunctionTag::testFunctionTagForAllSignatures() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestFunctionTag::testFunctionTagForAllSignatures()
QINFO  : TestFunctionTag::testRenameGlobalFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [43ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [43ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestFunctionTag::testRenameGlobalFunction()
PASS   : TestFunctionTag::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 141ms
********* Finished testing of TestFunctionTag *********
```

</details>

| Case | Result |
|---|---|
| `TestFunctionTag::initTestCase()` | PASS |
| `TestFunctionTag::testFunctionTagForSpecificSignature()` | PASS |
| `TestFunctionTag::testFunctionTagForAllSignatures()` | PASS |
| `TestFunctionTag::testRenameGlobalFunction()` | PASS |
| `TestFunctionTag::cleanupTestCase()` | PASS |

<a id="on-17"></a>

## 17. testimplicitconversions · 6 passed

```sh
/usr/share/apiextractor/tests/testimplicitconversions
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestImplicitConversions *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestImplicitConversions::initTestCase()
QINFO  : TestImplicitConversions::testWithPrivateCtors() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithPrivateCtors()
QINFO  : TestImplicitConversions::testWithModifiedVisibility() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithModifiedVisibility()
QINFO  : TestImplicitConversions::testWithAddedCtor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithAddedCtor()
QINFO  : TestImplicitConversions::testWithExternalConversionOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestImplicitConversions::testWithExternalConversionOperator()
PASS   : TestImplicitConversions::cleanupTestCase()
Totals: 6 passed, 0 failed, 0 skipped, 0 blacklisted, 170ms
********* Finished testing of TestImplicitConversions *********
```

</details>

| Case | Result |
|---|---|
| `TestImplicitConversions::initTestCase()` | PASS |
| `TestImplicitConversions::testWithPrivateCtors()` | PASS |
| `TestImplicitConversions::testWithModifiedVisibility()` | PASS |
| `TestImplicitConversions::testWithAddedCtor()` | PASS |
| `TestImplicitConversions::testWithExternalConversionOperator()` | PASS |
| `TestImplicitConversions::cleanupTestCase()` | PASS |

<a id="on-18"></a>

## 18. testinserttemplate · 4 passed

```sh
/usr/share/apiextractor/tests/testinserttemplate
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00017.log`

```text
********* Start testing of TestInsertTemplate *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestInsertTemplate::initTestCase()
QINFO  : TestInsertTemplate::testInsertTemplateOnClassInjectCode() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [40ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [40ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [40ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [40ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [40ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnClassInjectCode()
QINFO  : TestInsertTemplate::testInsertTemplateOnModuleInjectCode() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [41ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [41ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in typesystem (60).             [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [41ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestInsertTemplate::testInsertTemplateOnModuleInjectCode()
PASS   : TestInsertTemplate::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 84ms
********* Finished testing of TestInsertTemplate *********
```

</details>

| Case | Result |
|---|---|
| `TestInsertTemplate::initTestCase()` | PASS |
| `TestInsertTemplate::testInsertTemplateOnClassInjectCode()` | PASS |
| `TestInsertTemplate::testInsertTemplateOnModuleInjectCode()` | PASS |
| `TestInsertTemplate::cleanupTestCase()` | PASS |

<a id="on-19"></a>

## 19. testmodifydocumentation · 4 passed

```sh
/usr/share/apiextractor/tests/testmodifydocumentation
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestModifyDocumentation *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestModifyDocumentation::initTestCase()
QINFO  : TestModifyDocumentation::testModifyDocumentation() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testModifyDocumentation()
QINFO  : TestModifyDocumentation::testInjectAddedFunctionDocumentation() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestModifyDocumentation::testInjectAddedFunctionDocumentation()
PASS   : TestModifyDocumentation::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 84ms
********* Finished testing of TestModifyDocumentation *********
```

</details>

| Case | Result |
|---|---|
| `TestModifyDocumentation::initTestCase()` | PASS |
| `TestModifyDocumentation::testModifyDocumentation()` | PASS |
| `TestModifyDocumentation::testInjectAddedFunctionDocumentation()` | PASS |
| `TestModifyDocumentation::cleanupTestCase()` | PASS |

<a id="on-20"></a>

## 20. testmodifyfunction · 19 passed

```sh
/usr/share/apiextractor/tests/testmodifyfunction
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00019.log`

```text
********* Start testing of TestModifyFunction *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestModifyFunction::initTestCase()
QINFO  : TestModifyFunction::testOwnershipTransfer() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [41ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [41ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [41ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testOwnershipTransfer()
QINFO  : TestModifyFunction::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testWithApiVersion()
QINFO  : TestModifyFunction::testAllowThread() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [36ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [36ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [36ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [36ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testAllowThread()
QINFO  : TestModifyFunction::testRenameArgument(fixed_string) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [43ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [43ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [44ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testRenameArgument(fixed_string)
QINFO  : TestModifyFunction::testRenameArgument(regular_expression) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [33ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [33ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [33ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [33ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testRenameArgument(regular_expression)
QINFO  : TestModifyFunction::invalidateAfterUse() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [45ms] Generated class model (5).                                  [\x1b[0;32mOK\x1b[0m]
   [45ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [45ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [45ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [45ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in typesystem (65).             [\x1b[0;32mOK\x1b[0m]
   [45ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [45ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::invalidateAfterUse()
QINFO  : TestModifyFunction::testGlobalFunctionModification() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testGlobalFunctionModification()
QINFO  : TestModifyFunction::testScopedModifications(none) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [43ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [43ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(none)
QINFO  : TestModifyFunction::testScopedModifications(modify-function1) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [41ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [41ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [41ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(modify-function1)
QINFO  : TestModifyFunction::testScopedModifications(modify-function2) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [40ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [40ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [40ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [40ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [41ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(modify-function2)
QINFO  : TestModifyFunction::testScopedModifications(typesystem-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(typesystem-on)
QINFO  : TestModifyFunction::testScopedModifications(class-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [44ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [44ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [44ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(class-on)
QINFO  : TestModifyFunction::testScopedModifications(baseclass-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [44ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [44ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [44ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(baseclass-on)
QINFO  : TestModifyFunction::testScopedModifications(override-class-on) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [39ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [39ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [39ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [39ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [39ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [39ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [39ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [39ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestModifyFunction::testScopedModifications(override-class-on)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s1)
PASS   : TestModifyFunction::testSnakeCaseRenaming(s2)
PASS   : TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)
PASS   : TestModifyFunction::cleanupTestCase()
Totals: 19 passed, 0 failed, 0 skipped, 0 blacklisted, 589ms
********* Finished testing of TestModifyFunction *********
```

</details>

| Case | Result |
|---|---|
| `TestModifyFunction::initTestCase()` | PASS |
| `TestModifyFunction::testOwnershipTransfer()` | PASS |
| `TestModifyFunction::testWithApiVersion()` | PASS |
| `TestModifyFunction::testAllowThread()` | PASS |
| `TestModifyFunction::testRenameArgument(fixed_string)` | PASS |
| `TestModifyFunction::testRenameArgument(regular_expression)` | PASS |
| `TestModifyFunction::invalidateAfterUse()` | PASS |
| `TestModifyFunction::testGlobalFunctionModification()` | PASS |
| `TestModifyFunction::testScopedModifications(none)` | PASS |
| `TestModifyFunction::testScopedModifications(modify-function1)` | PASS |
| `TestModifyFunction::testScopedModifications(modify-function2)` | PASS |
| `TestModifyFunction::testScopedModifications(typesystem-on)` | PASS |
| `TestModifyFunction::testScopedModifications(class-on)` | PASS |
| `TestModifyFunction::testScopedModifications(baseclass-on)` | PASS |
| `TestModifyFunction::testScopedModifications(override-class-on)` | PASS |
| `TestModifyFunction::testSnakeCaseRenaming(s1)` | PASS |
| `TestModifyFunction::testSnakeCaseRenaming(s2)` | PASS |
| `TestModifyFunction::testSnakeCaseRenaming(consecutive-uppercase)` | PASS |
| `TestModifyFunction::cleanupTestCase()` | PASS |

<a id="on-21"></a>

## 21. testmultipleinheritance · 3 passed

```sh
/usr/share/apiextractor/tests/testmultipleinheritance
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestMultipleInheritance *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestMultipleInheritance::initTestCase()
QINFO  : TestMultipleInheritance::testVirtualClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestMultipleInheritance::testVirtualClass()
PASS   : TestMultipleInheritance::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 44ms
********* Finished testing of TestMultipleInheritance *********
```

</details>

| Case | Result |
|---|---|
| `TestMultipleInheritance::initTestCase()` | PASS |
| `TestMultipleInheritance::testVirtualClass()` | PASS |
| `TestMultipleInheritance::cleanupTestCase()` | PASS |

<a id="on-22"></a>

## 22. testnamespace · 4 passed

```sh
/usr/share/apiextractor/tests/testnamespace
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00021.log`

```text
********* Start testing of NamespaceTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : NamespaceTest::initTestCase()
QINFO  : NamespaceTest::testNamespaceMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [44ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [44ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [44ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [44ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in typesystem (64).             [\x1b[0;32mOK\x1b[0m]
   [44ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [45ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : NamespaceTest::testNamespaceMembers()
QINFO  : NamespaceTest::testNamespaceInnerClassMembers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (63).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : NamespaceTest::testNamespaceInnerClassMembers()
PASS   : NamespaceTest::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 89ms
********* Finished testing of NamespaceTest *********
```

</details>

| Case | Result |
|---|---|
| `NamespaceTest::initTestCase()` | PASS |
| `NamespaceTest::testNamespaceMembers()` | PASS |
| `NamespaceTest::testNamespaceInnerClassMembers()` | PASS |
| `NamespaceTest::cleanupTestCase()` | PASS |

<a id="on-23"></a>

## 23. testnestedtypes · 4 passed

```sh
/usr/share/apiextractor/tests/testnestedtypes
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00022.log`

```text
********* Start testing of TestNestedTypes *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestNestedTypes::initTestCase()
QINFO  : TestNestedTypes::testNestedTypesModifications() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [46ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [46ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [46ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [47ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [47ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in typesystem (63).             [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [47ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestNestedTypes::testNestedTypesModifications()
QINFO  : TestNestedTypes::testDuplicationOfNestedTypes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestNestedTypes::testDuplicationOfNestedTypes()
PASS   : TestNestedTypes::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 92ms
********* Finished testing of TestNestedTypes *********
```

</details>

| Case | Result |
|---|---|
| `TestNestedTypes::initTestCase()` | PASS |
| `TestNestedTypes::testNestedTypesModifications()` | PASS |
| `TestNestedTypes::testDuplicationOfNestedTypes()` | PASS |
| `TestNestedTypes::cleanupTestCase()` | PASS |

<a id="on-24"></a>

## 24. testnumericaltypedef · 4 passed

```sh
/usr/share/apiextractor/tests/testnumericaltypedef
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00023.log`

```text
********* Start testing of TestNumericalTypedef *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestNumericalTypedef::initTestCase()
QINFO  : TestNumericalTypedef::testNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [47ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [47ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [47ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [47ms] Resolved typedefs (1).                                      [\x1b[0;32mOK\x1b[0m]
   [47ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in typesystem (63).             [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [47ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestNumericalTypedef::testNumericalTypedef()
QINFO  : TestNumericalTypedef::testUnsignedNumericalTypedef() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [46ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [46ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [46ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [46ms] Resolved typedefs (1).                                      [\x1b[0;32mOK\x1b[0m]
   [46ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in typesystem (63).             [\x1b[0;32mOK\x1b[0m]
   [47ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [47ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestNumericalTypedef::testUnsignedNumericalTypedef()
PASS   : TestNumericalTypedef::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 97ms
********* Finished testing of TestNumericalTypedef *********
```

</details>

| Case | Result |
|---|---|
| `TestNumericalTypedef::initTestCase()` | PASS |
| `TestNumericalTypedef::testNumericalTypedef()` | PASS |
| `TestNumericalTypedef::testUnsignedNumericalTypedef()` | PASS |
| `TestNumericalTypedef::cleanupTestCase()` | PASS |

<a id="on-25"></a>

## 25. testprimitivetypetag · 3 passed

```sh
/usr/share/apiextractor/tests/testprimitivetypetag
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00024.log`

```text
********* Start testing of TestPrimitiveTypeTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestPrimitiveTypeTag::initTestCase()
QINFO  : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [48ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [48ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [48ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [48ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [48ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [48ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()
PASS   : TestPrimitiveTypeTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 50ms
********* Finished testing of TestPrimitiveTypeTag *********
```

</details>

| Case | Result |
|---|---|
| `TestPrimitiveTypeTag::initTestCase()` | PASS |
| `TestPrimitiveTypeTag::testPrimitiveTypeDefaultConstructor()` | PASS |
| `TestPrimitiveTypeTag::cleanupTestCase()` | PASS |

<a id="on-26"></a>

## 26. testrefcounttag · 4 passed

```sh
/usr/share/apiextractor/tests/testrefcounttag
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00025.log`

```text
********* Start testing of TestRefCountTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestRefCountTag::initTestCase()
QINFO  : TestRefCountTag::testReferenceCountTag() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [38ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [38ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [38ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [38ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [38ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [38ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestRefCountTag::testReferenceCountTag()
QINFO  : TestRefCountTag::testWithApiVersion() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [35ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [35ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [35ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [35ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestRefCountTag::testWithApiVersion()
PASS   : TestRefCountTag::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 76ms
********* Finished testing of TestRefCountTag *********
```

</details>

| Case | Result |
|---|---|
| `TestRefCountTag::initTestCase()` | PASS |
| `TestRefCountTag::testReferenceCountTag()` | PASS |
| `TestRefCountTag::testWithApiVersion()` | PASS |
| `TestRefCountTag::cleanupTestCase()` | PASS |

<a id="on-27"></a>

## 27. testreferencetopointer · 3 passed

```sh
/usr/share/apiextractor/tests/testreferencetopointer
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00026.log`

```text
********* Start testing of TestReferenceToPointer *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestReferenceToPointer::initTestCase()
QINFO  : TestReferenceToPointer::testReferenceToPointerArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [43ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [43ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [43ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [43ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [43ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [43ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestReferenceToPointer::testReferenceToPointerArgument()
PASS   : TestReferenceToPointer::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 45ms
********* Finished testing of TestReferenceToPointer *********
```

</details>

| Case | Result |
|---|---|
| `TestReferenceToPointer::initTestCase()` | PASS |
| `TestReferenceToPointer::testReferenceToPointerArgument()` | PASS |
| `TestReferenceToPointer::cleanupTestCase()` | PASS |

<a id="on-28"></a>

## 28. testremovefield · 4 passed

```sh
/usr/share/apiextractor/tests/testremovefield
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00027.log`

```text
********* Start testing of TestRemoveField *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestRemoveField::initTestCase()
QINFO  : TestRemoveField::testRemoveField() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [41ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [41ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [41ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [41ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [41ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [41ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestRemoveField::testRemoveField()
QINFO  : TestRemoveField::testConstExprField() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [36ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [36ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [36ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [36ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestRemoveField::testConstExprField()
PASS   : TestRemoveField::cleanupTestCase()
Totals: 4 passed, 0 failed, 0 skipped, 0 blacklisted, 79ms
********* Finished testing of TestRemoveField *********
```

</details>

| Case | Result |
|---|---|
| `TestRemoveField::initTestCase()` | PASS |
| `TestRemoveField::testRemoveField()` | PASS |
| `TestRemoveField::testConstExprField()` | PASS |
| `TestRemoveField::cleanupTestCase()` | PASS |

<a id="on-29"></a>

## 29. testremoveimplconv · 3 passed

```sh
/usr/share/apiextractor/tests/testremoveimplconv
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestRemoveImplConv *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestRemoveImplConv::initTestCase()
QINFO  : TestRemoveImplConv::testRemoveImplConv() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestRemoveImplConv::testRemoveImplConv()
PASS   : TestRemoveImplConv::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 49ms
********* Finished testing of TestRemoveImplConv *********
```

</details>

| Case | Result |
|---|---|
| `TestRemoveImplConv::initTestCase()` | PASS |
| `TestRemoveImplConv::testRemoveImplConv()` | PASS |
| `TestRemoveImplConv::cleanupTestCase()` | PASS |

<a id="on-30"></a>

## 30. testremoveoperatormethod · 3 passed

```sh
/usr/share/apiextractor/tests/testremoveoperatormethod
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00029.log`

```text
********* Start testing of TestRemoveOperatorMethod *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestRemoveOperatorMethod::initTestCase()
QINFO  : TestRemoveOperatorMethod::testRemoveOperatorMethod() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [52ms] Generated class model (6).                                  [\x1b[0;32mOK\x1b[0m]
   [52ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [52ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [52ms] Resolved typedefs (83).                                     [\x1b[0;32mOK\x1b[0m]
   [52ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [53ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [53ms] Checked for inconsistencies in typesystem (145).            [\x1b[0;32mOK\x1b[0m]
   [53ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [53ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestRemoveOperatorMethod::testRemoveOperatorMethod()
PASS   : TestRemoveOperatorMethod::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 55ms
********* Finished testing of TestRemoveOperatorMethod *********
```

</details>

| Case | Result |
|---|---|
| `TestRemoveOperatorMethod::initTestCase()` | PASS |
| `TestRemoveOperatorMethod::testRemoveOperatorMethod()` | PASS |
| `TestRemoveOperatorMethod::cleanupTestCase()` | PASS |

<a id="on-31"></a>

## 31. testresolvetype · 21 passed

```sh
/usr/share/apiextractor/tests/testresolvetype
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00030.log`

```text
********* Start testing of TestResolveType *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestResolveType::initTestCase()
QINFO  : TestResolveType::testResolveReturnTypeFromParentScope() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [39ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [39ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [39ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [39ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [39ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [39ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [39ms] Checked for inconsistencies in typesystem (64).             [\x1b[0;32mOK\x1b[0m]
   [39ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [39ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestResolveType::testResolveReturnTypeFromParentScope()
QINFO  : TestResolveType::testFixDefaultArguments() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
  [355ms] Generated class model (10).                                 [\x1b[0;32mOK\x1b[0m]
  [355ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
  [355ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
  [355ms] Resolved typedefs (113).                                    [\x1b[0;32mOK\x1b[0m]
  [355ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
  [355ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
  [355ms] Checked for inconsistencies in typesystem (172).            [\x1b[0;32mOK\x1b[0m]
  [355ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
  [355ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestResolveType::testFixDefaultArguments(int)
PASS   : TestResolveType::testFixDefaultArguments(int-macro)
PASS   : TestResolveType::testFixDefaultArguments(int-enum)
PASS   : TestResolveType::testFixDefaultArguments(list)
PASS   : TestResolveType::testFixDefaultArguments(partially qualified list)
PASS   : TestResolveType::testFixDefaultArguments(qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(class from unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from partially qualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from unqualified class field)
PASS   : TestResolveType::testFixDefaultArguments(self from qualified enum)
PASS   : TestResolveType::testFixDefaultArguments(self from enum)
PASS   : TestResolveType::testFixDefaultArguments(enum from static field)
QINFO  : TestResolveType::testCppTypes() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [38ms] Generated class model (3).                                  [\x1b[0;32mOK\x1b[0m]
   [38ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [38ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [38ms] Resolved typedefs (83).                                     [\x1b[0;32mOK\x1b[0m]
   [38ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in typesystem (142).            [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [39ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestResolveType::testCppTypes()
PASS   : TestResolveType::cleanupTestCase()
Totals: 21 passed, 0 failed, 0 skipped, 0 blacklisted, 437ms
********* Finished testing of TestResolveType *********
```

</details>

| Case | Result |
|---|---|
| `TestResolveType::initTestCase()` | PASS |
| `TestResolveType::testResolveReturnTypeFromParentScope()` | PASS |
| `TestResolveType::testFixDefaultArguments(int)` | PASS |
| `TestResolveType::testFixDefaultArguments(int-macro)` | PASS |
| `TestResolveType::testFixDefaultArguments(int-enum)` | PASS |
| `TestResolveType::testFixDefaultArguments(list)` | PASS |
| `TestResolveType::testFixDefaultArguments(partially qualified list)` | PASS |
| `TestResolveType::testFixDefaultArguments(qualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(partially qualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(unqualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(class from qualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(class from partially qualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(class from unqualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(self from qualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(self from partially qualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(self from unqualified class field)` | PASS |
| `TestResolveType::testFixDefaultArguments(self from qualified enum)` | PASS |
| `TestResolveType::testFixDefaultArguments(self from enum)` | PASS |
| `TestResolveType::testFixDefaultArguments(enum from static field)` | PASS |
| `TestResolveType::testCppTypes()` | PASS |
| `TestResolveType::cleanupTestCase()` | PASS |

<a id="on-32"></a>

## 32. testreverseoperators · 5 passed

```sh
/usr/share/apiextractor/tests/testreverseoperators
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00031.log`

```text
********* Start testing of TestReverseOperators *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestReverseOperators::initTestCase()
QINFO  : TestReverseOperators::testReverseSum() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [36ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [36ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [36ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [37ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [37ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestReverseOperators::testReverseSum()
QINFO  : TestReverseOperators::testReverseSumWithAmbiguity() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [37ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [38ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [38ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [38ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [38ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [38ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [39ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestReverseOperators::testReverseSumWithAmbiguity()
QINFO  : TestReverseOperators::testSpaceshipOperator() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [37ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [37ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [37ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [37ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [37ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [37ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [37ms] Checked for inconsistencies in typesystem (61).             [\x1b[0;32mOK\x1b[0m]
   [37ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [37ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestReverseOperators::testSpaceshipOperator()
PASS   : TestReverseOperators::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 116ms
********* Finished testing of TestReverseOperators *********
```

</details>

| Case | Result |
|---|---|
| `TestReverseOperators::initTestCase()` | PASS |
| `TestReverseOperators::testReverseSum()` | PASS |
| `TestReverseOperators::testReverseSumWithAmbiguity()` | PASS |
| `TestReverseOperators::testSpaceshipOperator()` | PASS |
| `TestReverseOperators::cleanupTestCase()` | PASS |

<a id="on-33"></a>

## 33. testtemplates · 18 passed

```sh
/usr/share/apiextractor/tests/testtemplates
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00032.log`

```text
********* Start testing of TestTemplates *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestTemplates::initTestCase()
QINFO  : TestTemplates::testTemplateOnContainers() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [40ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [40ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [40ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [40ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [40ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in typesystem (68).             [\x1b[0;32mOK\x1b[0m]
   [40ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [41ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateOnContainers()
QWARN  : TestTemplates::testTemplateWithNamespace() qt.shiboken: Duplicate type entry: 'Url'
QINFO  : TestTemplates::testTemplateWithNamespace() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [33ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [33ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [33ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in typesystem (65).             [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [33ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateWithNamespace()
QINFO  : TestTemplates::testTemplateValueAsArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [35ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [35ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [35ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [35ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateValueAsArgument()
QINFO  : TestTemplates::testTemplatePointerAsArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [36ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [36ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [36ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [37ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplatePointerAsArgument()
QINFO  : TestTemplates::testTemplateReferenceAsArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [36ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [36ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [36ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [36ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [36ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [36ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateReferenceAsArgument()
QINFO  : TestTemplates::testTemplateParameterFixup() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [33ms] Generated class model (1).                                  [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [33ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [33ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [33ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateParameterFixup()
QINFO  : TestTemplates::testInheritanceFromContainterTemplate() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [33ms] Generated class model (3).                                  [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [33ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [33ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in typesystem (63).             [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [34ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testInheritanceFromContainterTemplate()
QINFO  : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [35ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated enum model (1).                                   [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [35ms] Resolved typedefs (1).                                      [\x1b[0;32mOK\x1b[0m]
   [35ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in typesystem (66).             [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [35ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()
QINFO  : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [33ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [33ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [33ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [33ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in typesystem (67).             [\x1b[0;32mOK\x1b[0m]
   [33ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [33ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()
QINFO  : TestTemplates::testTypedefOfInstantiationOfTemplateClass() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [35ms] Generated class model (0).                                  [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [35ms] Generated namespace model (1).                              [\x1b[0;32mOK\x1b[0m]
   [35ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [35ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in typesystem (65).             [\x1b[0;32mOK\x1b[0m]
   [35ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [35ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestTemplates::testTypedefOfInstantiationOfTemplateClass()
QINFO  : TestTemplates::testContainerTypeIncompleteArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testContainerTypeIncompleteArgument()
QINFO  : TestTemplates::testNonTypeTemplates() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testNonTypeTemplates()
QINFO  : TestTemplates::testTemplateTypeDefs(global-namespace) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(global-namespace)
QINFO  : TestTemplates::testTemplateTypeDefs(namespace-Std) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(namespace-Std)
QINFO  : TestTemplates::testTemplateTypeDefs(nested-class) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeDefs(nested-class)
QINFO  : TestTemplates::testTemplateTypeAliases() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTemplates::testTemplateTypeAliases()
PASS   : TestTemplates::cleanupTestCase()
Totals: 18 passed, 0 failed, 0 skipped, 0 blacklisted, 590ms
********* Finished testing of TestTemplates *********
```

</details>

| Case | Result |
|---|---|
| `TestTemplates::initTestCase()` | PASS |
| `TestTemplates::testTemplateOnContainers()` | PASS |
| `TestTemplates::testTemplateWithNamespace()` | PASS |
| `TestTemplates::testTemplateValueAsArgument()` | PASS |
| `TestTemplates::testTemplatePointerAsArgument()` | PASS |
| `TestTemplates::testTemplateReferenceAsArgument()` | PASS |
| `TestTemplates::testTemplateParameterFixup()` | PASS |
| `TestTemplates::testInheritanceFromContainterTemplate()` | PASS |
| `TestTemplates::testTemplateInheritanceMixedWithForwardDeclaration()` | PASS |
| `TestTemplates::testTemplateInheritanceMixedWithNamespaceAndForwardDeclaration()` | PASS |
| `TestTemplates::testTypedefOfInstantiationOfTemplateClass()` | PASS |
| `TestTemplates::testContainerTypeIncompleteArgument()` | PASS |
| `TestTemplates::testNonTypeTemplates()` | PASS |
| `TestTemplates::testTemplateTypeDefs(global-namespace)` | PASS |
| `TestTemplates::testTemplateTypeDefs(namespace-Std)` | PASS |
| `TestTemplates::testTemplateTypeDefs(nested-class)` | PASS |
| `TestTemplates::testTemplateTypeAliases()` | PASS |
| `TestTemplates::cleanupTestCase()` | PASS |

<a id="on-34"></a>

## 34. testtoposort · 5 passed

```sh
/usr/share/apiextractor/tests/testtoposort
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestTopoSort *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestTopoSort::initTestCase()
PASS   : TestTopoSort::testTopoSort(DAG)
PASS   : TestTopoSort::testTopoSort(No edges)
PASS   : TestTopoSort::testTopoSort(Cyclic)
PASS   : TestTopoSort::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 1ms
********* Finished testing of TestTopoSort *********
```

</details>

| Case | Result |
|---|---|
| `TestTopoSort::initTestCase()` | PASS |
| `TestTopoSort::testTopoSort(DAG)` | PASS |
| `TestTopoSort::testTopoSort(No edges)` | PASS |
| `TestTopoSort::testTopoSort(Cyclic)` | PASS |
| `TestTopoSort::cleanupTestCase()` | PASS |

<a id="on-35"></a>

## 35. testtyperevision · 7 passed

```sh
/usr/share/apiextractor/tests/testtyperevision
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestTypeRevision *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestTypeRevision::initTestCase()
QINFO  : TestTypeRevision::testRevisionAttr() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testRevisionAttr()
QINFO  : TestTypeRevision::testVersion(none) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(none)
QINFO  : TestTypeRevision::testVersion(1.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(1.0)
QINFO  : TestTypeRevision::testVersion(2.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(2.0)
QINFO  : TestTypeRevision::testVersion(3.0) qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestTypeRevision::testVersion(3.0)
PASS   : TestTypeRevision::cleanupTestCase()
Totals: 7 passed, 0 failed, 0 skipped, 0 blacklisted, 189ms
********* Finished testing of TestTypeRevision *********
```

</details>

| Case | Result |
|---|---|
| `TestTypeRevision::initTestCase()` | PASS |
| `TestTypeRevision::testRevisionAttr()` | PASS |
| `TestTypeRevision::testVersion(none)` | PASS |
| `TestTypeRevision::testVersion(1.0)` | PASS |
| `TestTypeRevision::testVersion(2.0)` | PASS |
| `TestTypeRevision::testVersion(3.0)` | PASS |
| `TestTypeRevision::cleanupTestCase()` | PASS |

<a id="on-36"></a>

## 36. testvaluetypedefaultctortag · 3 passed

```sh
/usr/share/apiextractor/tests/testvaluetypedefaultctortag
```

<details>
<summary>Command output · exit 0 · ANSI escapes shown</summary>

[Raw output in ZIP](evidence/python-pyside6-68aa4991ed07.zip) · `x86_64/ON/results/entry-00035.log`

```text
********* Start testing of TestValueTypeDefaultCtorTag *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestValueTypeDefaultCtorTag::initTestCase()
QINFO  : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
   [42ms] Generated class model (2).                                  [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated enum model (0).                                   [\x1b[0;32mOK\x1b[0m]
   [42ms] Generated namespace model (0).                              [\x1b[0;32mOK\x1b[0m]
   [42ms] Resolved typedefs (0).                                      [\x1b[0;32mOK\x1b[0m]
   [42ms] Fixed class inheritance.                                    [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in class model.                 [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in typesystem (62).             [\x1b[0;32mOK\x1b[0m]
   [42ms] Checked for inconsistencies in function modifications.      [\x1b[0;32mOK\x1b[0m]
   [42ms] Wrote log files.                                            [\x1b[0;32mOK\x1b[0m]
PASS   : TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()
PASS   : TestValueTypeDefaultCtorTag::cleanupTestCase()
Totals: 3 passed, 0 failed, 0 skipped, 0 blacklisted, 44ms
********* Finished testing of TestValueTypeDefaultCtorTag *********
```

</details>

| Case | Result |
|---|---|
| `TestValueTypeDefaultCtorTag::initTestCase()` | PASS |
| `TestValueTypeDefaultCtorTag::testValueTypeDefaultCtorTagArgument()` | PASS |
| `TestValueTypeDefaultCtorTag::cleanupTestCase()` | PASS |

<a id="on-37"></a>

## 37. testvoidarg · 5 passed

```sh
/usr/share/apiextractor/tests/testvoidarg
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of TestVoidArg *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : TestVoidArg::initTestCase()
QINFO  : TestVoidArg::testVoidParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidParsedFunction()
QINFO  : TestVoidArg::testVoidPointerParsedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidPointerParsedFunction()
QINFO  : TestVoidArg::testVoidAddedFunction() qt.shiboken: CLANG v23/0.64 targeting "x86_64-openruyi-linux"/gnu, 64bit.
PASS   : TestVoidArg::testVoidAddedFunction()
PASS   : TestVoidArg::cleanupTestCase()
Totals: 5 passed, 0 failed, 0 skipped, 0 blacklisted, 121ms
********* Finished testing of TestVoidArg *********
```

</details>

| Case | Result |
|---|---|
| `TestVoidArg::initTestCase()` | PASS |
| `TestVoidArg::testVoidParsedFunction()` | PASS |
| `TestVoidArg::testVoidPointerParsedFunction()` | PASS |
| `TestVoidArg::testVoidAddedFunction()` | PASS |
| `TestVoidArg::cleanupTestCase()` | PASS |

<a id="on-38"></a>

## 38. qtxmltosphinxtest · 16 passed

```sh
/usr/share/shiboken6/tests/qtxmltosphinxtest
```

<details>
<summary>Command output · exit 0</summary>

```text
********* Start testing of QtXmlToSphinxTest *********
Config: Using QtTest library 6.12.1, Qt 6.12.1 (x86_64-little_endian-lp64 shared (dynamic) release build; by GCC 16.2.1 20261211), openruyi Creek
PASS   : QtXmlToSphinxTest::initTestCase()
PASS   : QtXmlToSphinxTest::testTable(emptyString)
PASS   : QtXmlToSphinxTest::testTable(testSimpleTable)
PASS   : QtXmlToSphinxTest::testTable(testColSpan)
PASS   : QtXmlToSphinxTest::testTable(testRowSpan)
PASS   : QtXmlToSphinxTest::testTable(testComplexTable)
PASS   : QtXmlToSphinxTest::testTable(testRowSpan2)
PASS   : QtXmlToSphinxTest::testTable(testNestedList)
XFAIL  : QtXmlToSphinxTest::testTable(testBrokenTable) testBrokenTable fails
   Loc: [/home/abuild/rpmbuild/BUILD/python-pyside6-6.12.0-build/python-pyside6-6.12.0/sources/shiboken6_generator/tests/qtxmltosphinxtest/qtxmltosphinxtest.cpp(388)]
PASS   : QtXmlToSphinxTest::testTable(testBrokenTable)
PASS   : QtXmlToSphinxTest::testTableFormatting(normal)
PASS   : QtXmlToSphinxTest::testTableFormatting(multi-line)
PASS   : QtXmlToSphinxTest::testTableFormattingIoDevice(normal)
PASS   : QtXmlToSphinxTest::testTableFormattingIoDevice(multi-line)
PASS   : QtXmlToSphinxTest::testSnippetExtraction(c++)
PASS   : QtXmlToSphinxTest::testSnippetExtraction(Python)
PASS   : QtXmlToSphinxTest::cleanupTestCase()
Totals: 16 passed, 0 failed, 0 skipped, 0 blacklisted, 6ms
********* Finished testing of QtXmlToSphinxTest *********
```

</details>

Qt logged `XFAIL` for an assertion in `testTable(testBrokenTable)`, then reported `PASS` for that case. The suite passed all 16 cases.

| Case | Result |
|---|---|
| `QtXmlToSphinxTest::initTestCase()` | PASS |
| `QtXmlToSphinxTest::testTable(emptyString)` | PASS |
| `QtXmlToSphinxTest::testTable(testSimpleTable)` | PASS |
| `QtXmlToSphinxTest::testTable(testColSpan)` | PASS |
| `QtXmlToSphinxTest::testTable(testRowSpan)` | PASS |
| `QtXmlToSphinxTest::testTable(testComplexTable)` | PASS |
| `QtXmlToSphinxTest::testTable(testRowSpan2)` | PASS |
| `QtXmlToSphinxTest::testTable(testNestedList)` | PASS |
| `QtXmlToSphinxTest::testTable(testBrokenTable)` | PASS |
| `QtXmlToSphinxTest::testTableFormatting(normal)` | PASS |
| `QtXmlToSphinxTest::testTableFormatting(multi-line)` | PASS |
| `QtXmlToSphinxTest::testTableFormattingIoDevice(normal)` | PASS |
| `QtXmlToSphinxTest::testTableFormattingIoDevice(multi-line)` | PASS |
| `QtXmlToSphinxTest::testSnippetExtraction(c++)` | PASS |
| `QtXmlToSphinxTest::testSnippetExtraction(Python)` | PASS |
| `QtXmlToSphinxTest::cleanupTestCase()` | PASS |
