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

from code_tools_grocsoftware.common.gen_name import GenerateNames

from code_tools_grocsoftware.cpp_gen.gen_name import GenerateCppName
from code_tools_grocsoftware.python_gen.gen_name import GeneratePythonName
from code_tools_grocsoftware.typescript_gen.gen_name import GenerateTypescriptName

prog_langs = [("python",GeneratePythonName),
              ("cpp", GenerateCppName),
              ("typescript", GenerateTypescriptName)]

def test001_gen_name_cpp():
    """!
    @brief Test GenerateCppName class construction
    """
    # Create a GenerateCppName object
    name_gen_cpp = GenerateCppName("LocalLanguageSelect")
    assert isinstance(name_gen_cpp, GenerateCppName)

    assert hasattr(name_gen_cpp, "base_name")
    assert name_gen_cpp.base_name == "LocalLanguageSelect"

    assert hasattr(name_gen_cpp, "gen_class_name")
    assert hasattr(name_gen_cpp, "gen_mock_class_name")
    assert hasattr(name_gen_cpp, "gen_unittest_target_name")
    assert hasattr(name_gen_cpp, "gen_import_list")
    assert hasattr(name_gen_cpp, "gen_inc_file_name")
    assert hasattr(name_gen_cpp, "gen_src_file_name")
    assert hasattr(name_gen_cpp, "gen_test_file_name")
    assert hasattr(name_gen_cpp, "gen_mock_inc_file_name")
    assert hasattr(name_gen_cpp, "gen_mock_src_file_name")

def test002_gen_name_py():
    """!
    @brief Test GeneratePythonName class construction
    """
    # Create a GeneratePythonName object
    name_gen_py = GeneratePythonName("LocalLanguageSelect")
    assert isinstance(name_gen_py, GeneratePythonName)
    assert hasattr(name_gen_py, "base_name")
    assert name_gen_py.base_name == "LocalLanguageSelect"

    assert hasattr(name_gen_py, "base_file_name")
    assert name_gen_py.base_file_name == "local_language_select"

    assert hasattr(name_gen_py, "gen_class_name")
    assert hasattr(name_gen_py, "gen_mock_class_name")
    assert hasattr(name_gen_py, "gen_unittest_target_name")
    assert hasattr(name_gen_py, "gen_import_list")
    assert hasattr(name_gen_py, "gen_inc_file_name")
    assert hasattr(name_gen_py, "gen_src_file_name")
    assert hasattr(name_gen_py, "gen_test_file_name")
    assert hasattr(name_gen_py, "gen_mock_inc_file_name")
    assert hasattr(name_gen_py, "gen_mock_src_file_name")

def test003_gen_name_ts():
    """!
    @brief Test GenerateTypescriptName class construction
    """
    # Create a GeneratePythonName object
    name_gen_ts = GenerateTypescriptName("LocalLanguageSelect")
    assert isinstance(name_gen_ts, GenerateTypescriptName)
    assert hasattr(name_gen_ts, "base_name")
    assert name_gen_ts.base_name == "LocalLanguageSelect"

    assert hasattr(name_gen_ts, "gen_class_name")
    assert hasattr(name_gen_ts, "gen_mock_class_name")
    assert hasattr(name_gen_ts, "gen_unittest_target_name")
    assert hasattr(name_gen_ts, "gen_import_list")
    assert hasattr(name_gen_ts, "gen_inc_file_name")
    assert hasattr(name_gen_ts, "gen_src_file_name")
    assert hasattr(name_gen_ts, "gen_test_file_name")
    assert hasattr(name_gen_ts, "gen_mock_inc_file_name")
    assert hasattr(name_gen_ts, "gen_mock_src_file_name")

def test004_gen_name_common():
    """!
    @brief Test GenerateNames class construction
    """
    for prog_lang, class_type in prog_langs:
        # Create a GenerateNames object
        name_gen = GenerateNames("LocalLanguageSelect", prog_lang)
        assert isinstance(name_gen, GenerateNames)

        assert hasattr(name_gen, "name_gen"), "Missing name_gen for "+prog_lang
        assert isinstance(name_gen.name_gen, class_type), "Incorrect name_gen type for "+prog_lang

        assert hasattr(name_gen, "gen_class_name"), "Missing gen_class_name for "+prog_lang
        assert hasattr(name_gen, "gen_mock_class_name"), "Missing gen_mock_class_name for "+prog_lang
        assert hasattr(name_gen, "gen_unittest_target_name"), "Missing gen_unittest_target_name for "+prog_lang
        assert hasattr(name_gen, "gen_import_list"), "Missing gen_import_list for "+prog_lang
        assert hasattr(name_gen, "gen_inc_file_name"), "Missing gen_inc_file_name for "+prog_lang
        assert hasattr(name_gen, "gen_src_file_name"), "Missing gen_src_file_name for "+prog_lang
        assert hasattr(name_gen, "gen_test_file_name"), "Missing gen_test_file_name for "+prog_lang
        assert hasattr(name_gen, "gen_mock_inc_file_name"), "Missing gen_mock_inc_file_name for "+prog_lang
        assert hasattr(name_gen, "gen_mock_src_file_name"), "Missing gen_mock_src_file_name for "+prog_lang

def test005_gen_class_name():
    """!
    @brief Test GenerateNames class gen_class_name method
    """
    for prog_lang, _ in prog_langs:
        # Create a GenerateNames object
        name_gen = GenerateNames("LocalLanguageSelect", prog_lang)

        assert name_gen.gen_class_name() == "LocalLanguageSelect", prog_lang
        assert name_gen.gen_class_name("python") == "LocalLanguageSelectPython", prog_lang
        assert name_gen.gen_class_name("Java") == "LocalLanguageSelectJava", prog_lang
        assert name_gen.gen_class_name("CSharp") == "LocalLanguageSelectCsharp", prog_lang
        assert name_gen.gen_class_name("") == "LocalLanguageSelect", prog_lang

def test006_gen_mock_class_name():
    """!
    @brief Test GenerateNames class gen_mock_class_name method
    """
    for prog_lang, _ in prog_langs:
        # Create a GenerateNames object
        name_gen = GenerateNames("LocalLanguageSelect", prog_lang)
        assert name_gen.gen_mock_class_name() == "MockLocalLanguageSelect", prog_lang

def test007_gen_unittest_target_name():
    """!
    @brief Test GenerateNames class gen_unittest_target_name method
    """
    for prog_lang, _ in prog_langs:
        # Create a GenerateNames object
        name_gen = GenerateNames("LocalLanguageSelect", prog_lang)
        assert name_gen.gen_unittest_target_name() == "LocalLanguageSelectTest", prog_lang
        assert name_gen.gen_unittest_target_name("english") == "LocalLanguageSelectEnglishTest", prog_lang
        assert name_gen.gen_unittest_target_name("klingon") == "LocalLanguageSelectKlingonTest", prog_lang

def test008_gen_inc_file_name():
    """!
    @brief Test GenerateNames class gen_inc_file_name method
    """
    # Create a Python GenerateNames object
    name_gen = GenerateNames("BaseClass", "python")
    assert name_gen.gen_inc_file_name() == "base_class"
    assert name_gen.gen_inc_file_name("klingon") == "base_class_klingon"
    assert name_gen.gen_inc_file_name("Romulan") == "base_class_romulan"
    assert name_gen.gen_inc_file_name("orion") == "base_class_orion"
    assert name_gen.gen_inc_file_name("") == "base_class"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "CPP")
    assert name_gen.gen_inc_file_name() == "BaseClass.h"
    assert name_gen.gen_inc_file_name("klingon") == "BaseClassKlingon.h"
    assert name_gen.gen_inc_file_name("Romulan") == "BaseClassRomulan.h"
    assert name_gen.gen_inc_file_name("orion") == "BaseClassOrion.h"
    assert name_gen.gen_inc_file_name("") == "BaseClass.h"

    # Create a Typescript GenerateNames object
    name_gen = GenerateNames("BaseClass", "TypeScript")
    assert name_gen.gen_inc_file_name() == "BaseClass"
    assert name_gen.gen_inc_file_name("klingon") == "BaseClassKlingon"
    assert name_gen.gen_inc_file_name("Romulan") == "BaseClassRomulan"
    assert name_gen.gen_inc_file_name("orion") == "BaseClassOrion"
    assert name_gen.gen_inc_file_name("") == "BaseClass"

def test009_gen_src_file_name():
    """!
    @brief Test GenerateNames class gen_inc_file_name method
    """
    # Create a Python GenerateNames object
    name_gen = GenerateNames("BaseClass", "python")
    assert name_gen.gen_src_file_name() == "base_class.py"
    assert name_gen.gen_src_file_name("klingon") == "base_class_klingon.py"
    assert name_gen.gen_src_file_name("Romulan") == "base_class_romulan.py"
    assert name_gen.gen_src_file_name("orion") == "base_class_orion.py"
    assert name_gen.gen_src_file_name("") == "base_class.py"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "CPP")
    assert name_gen.gen_src_file_name() == "BaseClass.cpp"
    assert name_gen.gen_src_file_name("klingon") == "BaseClassKlingon.cpp"
    assert name_gen.gen_src_file_name("Romulan") == "BaseClassRomulan.cpp"
    assert name_gen.gen_src_file_name("orion") == "BaseClassOrion.cpp"
    assert name_gen.gen_src_file_name("") == "BaseClass.cpp"

    # Create a Typescript GenerateNames object
    name_gen = GenerateNames("BaseClass", "TypeScript")
    assert name_gen.gen_src_file_name() == "BaseClass.ts"
    assert name_gen.gen_src_file_name("klingon") == "BaseClassKlingon.ts"
    assert name_gen.gen_src_file_name("Romulan") == "BaseClassRomulan.ts"
    assert name_gen.gen_src_file_name("orion") == "BaseClassOrion.ts"
    assert name_gen.gen_src_file_name("") == "BaseClass.ts"

def test010_gen_import_list():
    """!
    @brief Test GenerateNames class gen_import_list method
    """
    lang_list = [None, "klingon", "Romulan", "orion", ""]

    # Create a Python GenerateNames object
    name_gen = GenerateNames("BaseClass", "python")

    import_list = name_gen.gen_import_list(lang_list, base_dir="language/src")
    assert len(import_list) == len(lang_list)
    assert import_list[0] == ("BaseClass", "language.src.base_class")
    assert import_list[1] == ("BaseClassKlingon", "language.src.base_class_klingon")
    assert import_list[2] == ("BaseClassRomulan", "language.src.base_class_romulan")
    assert import_list[3] == ("BaseClassOrion", "language.src.base_class_orion")
    assert import_list[4] == ("BaseClass", "language.src.base_class")

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "CPP")

    import_list = name_gen.gen_import_list(lang_list, base_dir="inc")
    assert len(import_list) == len(lang_list)
    assert import_list[0] == "inc/BaseClass.h"
    assert import_list[1] == "inc/BaseClassKlingon.h"
    assert import_list[2] == "inc/BaseClassRomulan.h"
    assert import_list[3] == "inc/BaseClassOrion.h"
    assert import_list[4] == "inc/BaseClass.h"

    # Create a Typescript GenerateNames object
    name_gen = GenerateNames("BaseClass", "TypeScript")

    import_list = name_gen.gen_import_list(lang_list, base_dir="language/src")
    assert len(import_list) == len(lang_list)
    assert import_list[0] == ("BaseClass", "language/src/BaseClass.ts")
    assert import_list[1] == ("BaseClassKlingon", "language/src/BaseClassKlingon.ts")
    assert import_list[2] == ("BaseClassRomulan", "language/src/BaseClassRomulan.ts")
    assert import_list[3] == ("BaseClassOrion", "language/src/BaseClassOrion.ts")
    assert import_list[4] == ("BaseClass", "language/src/BaseClass.ts")

def test011_gen_test_file_name():
    """!
    @brief Test GenerateNames class get_test_file_name method
    """
    # Create a Python GenerateNames object
    name_gen = GenerateNames("BaseClass", "python")

    assert name_gen.gen_test_file_name() == "test_base_class.py"
    assert name_gen.gen_test_file_name("klingon") == "test_base_class_klingon.py"
    assert name_gen.gen_test_file_name("romulan") == "test_base_class_romulan.py"
    assert name_gen.gen_test_file_name("Orion") == "test_base_class_orion.py"
    assert name_gen.gen_test_file_name("") == "test_base_class.py"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "Cpp")

    assert name_gen.gen_test_file_name() == "BaseClass_test.cpp"
    assert name_gen.gen_test_file_name("klingon") == "BaseClassKlingon_test.cpp"
    assert name_gen.gen_test_file_name("romulan") == "BaseClassRomulan_test.cpp"
    assert name_gen.gen_test_file_name("Orion") == "BaseClassOrion_test.cpp"
    assert name_gen.gen_test_file_name("") == "BaseClass_test.cpp"

    # Create a Typescript GenerateNames object
    name_gen = GenerateNames("BaseClass", "typescript")

    assert name_gen.gen_test_file_name() == "BaseClass.test.ts"
    assert name_gen.gen_test_file_name("klingon") == "BaseClassKlingon.test.ts"
    assert name_gen.gen_test_file_name("romulan") == "BaseClassRomulan.test.ts"
    assert name_gen.gen_test_file_name("Orion") == "BaseClassOrion.test.ts"
    assert name_gen.gen_test_file_name("") == "BaseClass.test.ts"

def test012_gen_mock_inc_file_name():
    """!
    @brief Test GenerateNames class gen_mock_inc_file_name method
    """
    # Create a Python GenerateNames object
    name_gen = GenerateNames("BaseClass", "python")
    assert name_gen.gen_mock_inc_file_name() == "base_class"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "cPP")
    assert name_gen.gen_mock_inc_file_name() == "mock_BaseClass.h"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "TypeScript")
    assert name_gen.gen_mock_inc_file_name() == "BaseClass"

def test013_gen_mock_src_file_name():
    """!
    @brief Test GenerateNames class gen_mock_src_file_name method
    """
    # Create a Python GenerateNames object
    name_gen = GenerateNames("BaseClass", "python")
    assert name_gen.gen_mock_src_file_name() == "mock_base_class.py"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "cpP")
    assert name_gen.gen_mock_src_file_name() == "mock_BaseClass.cpp"

    # Create a CPP GenerateNames object
    name_gen = GenerateNames("BaseClass", "TypeScript")
    assert name_gen.gen_mock_src_file_name() == "BaseClass.mock.ts"
