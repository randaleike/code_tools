"""@package test_programmer_tools
Unittest for programmer base tools utility
"""

#==========================================================================
# Copyright (c) 2025 Randal Eike
#
# Permission is hereby granted, free of charge, to any person obtaining a
# copy of self software and associated documentation files (the "Software"),
# to deal in the Software without restriction, including without limitation
# the rights to use, copy, modify, merge, publish, distribute, sublicense,
# and/or sell copies of the Software, and to permit persons to whom the
# Software is furnished to do so, subject to the following conditions:
#
# The above copyright notice and self permission notice shall be included
# in all copies or substantial portions of the Software.
#
# THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND,
# EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF
# MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
# IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY
# CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT,
# TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE
# SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
#==========================================================================

from code_tools_grocsoftware.python_gen.gen_name import GenerateName

def test001_gen_name():
    """!
    @brief Test GenerateName class
    """
    # Create a GenerateName object
    name_gen = GenerateName("LocalLanguageSelect")

    assert name_gen.base_name == "LocalLanguageSelect"
    assert name_gen.base_file_name == "local_language_select"

def test002_gen_class_name():
    """!
    @brief Test GenerateName class get_class_name method
    """
    # Create a GenerateName object
    name_gen = GenerateName("LocalLanguageSelect")

    assert name_gen.gen_class_name() == "LocalLanguageSelect"
    assert name_gen.gen_class_name("python") == "LocalLanguageSelectPython"
    assert name_gen.gen_class_name("Java") == "LocalLanguageSelectJava"
    assert name_gen.gen_class_name("CSharp") == "LocalLanguageSelectCsharp"
    assert name_gen.gen_class_name("") == "LocalLanguageSelect"

def test003_gen_import_name():
    """!
    @brief Test GenerateName class get_import_name method
    """
    # Create a GenerateName object
    name_gen = GenerateName("LocalLanguageSelect")

    path, classname = name_gen.gen_import_name("language/test")
    assert path == "language.test.local_language_select"
    assert classname == "LocalLanguageSelect"

    path, classname = name_gen.gen_import_name("language.", "python")
    assert path == "language.local_language_select_python"
    assert classname == "LocalLanguageSelectPython"

    path, classname = name_gen.gen_import_name("language.test", "Java")
    assert path == "language.test.local_language_select_java"
    assert classname == "LocalLanguageSelectJava"

    path, classname = name_gen.gen_import_name("language.python_gen", "CSharp")
    assert path == "language.python_gen.local_language_select_csharp"
    assert classname == "LocalLanguageSelectCsharp"

    path, classname = name_gen.gen_import_name("..", "")
    assert path == "..local_language_select"
    assert classname == "LocalLanguageSelect"

def test004_gen_file_name():
    """!
    @brief Test GenerateName class get_file_name method
    """
    # Create a GenerateName object
    name_gen = GenerateName("LocalLanguageSelect")

    assert name_gen.gen_file_name() == "local_language_select.py"
    assert name_gen.gen_file_name("python") == "local_language_select_python.py"
    assert name_gen.gen_file_name("Java") == "local_language_select_java.py"
    assert name_gen.gen_file_name("CSharp") == "local_language_select_csharp.py"
    assert name_gen.gen_file_name("") == "local_language_select.py"

def test005_gen_test_file_name():
    """!
    @brief Test GenerateName class get_test_file_name method
    """
    # Create a GenerateName object
    name_gen = GenerateName("LocalLanguageSelect")

    assert name_gen.gen_test_file_name() == "test_local_language_select.py"
    assert name_gen.gen_test_file_name("python") == "test_local_language_select_python.py"
    assert name_gen.gen_test_file_name("Java") == "test_local_language_select_java.py"
    assert name_gen.gen_test_file_name("CSharp") == "test_local_language_select_csharp.py"
    assert name_gen.gen_test_file_name("") == "test_local_language_select.py"
