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

from code_tools_grocsoftware.python_gen.pytest_helper import PyTestHelper
from code_tools_grocsoftware.base.doxygen_gen_tools import PyDoxyCommentGenerator

def test001_pytest_name():
    """!
    @brief Test GenerateName class
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    assert pytest is not None
    assert isinstance(pytest, PyTestHelper)
    assert hasattr(pytest, "doxygen")
    assert isinstance(pytest.doxygen, PyDoxyCommentGenerator)

def test002_pytest_test_case_open():
    """!
    @brief Test GenerateName class generate_test_case_open method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_test_case_open("MyTestCase", "MyTest")
    assert code_text is not None
    assert isinstance(code_text, list)
    assert len(code_text) > 0
    assert code_text[0] == "def test_MyTestCase_MyTest():\n"
    assert code_text[1] == '    """!\n'
    assert code_text[2] == "      @brief Test case MyTestCase, test MyTest\n"
    assert code_text[3] == '    """\n'

def test003_pytest_test_case_close():
    """!
    @brief Test GenerateName class generate_test_case_close method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_test_case_close()
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == ""

def test004_pytest_class_testvar():
    """!
    @brief Test GenerateName class generate_class_testvar method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_class_testvar("MyClass", [], "myVar", 4)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    myVar = MyClass()\n"

    code_text = pytest.generate_class_testvar("MyClass", ["1", "2"], "myVar", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  myVar = MyClass(1, 2)\n"

    code_text = pytest.generate_class_testvar("MyClass", ["1"], "myVar", 0)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "myVar = MyClass(1)\n"

def test005_pytest_testvar():
    """!
    @brief Test GenerateName class generate_testvar method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_testvar("testcall", [], "myVar", 4)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    myVar = testcall()\n"

    code_text = pytest.generate_testvar("testcall", ["1", "2"], "myVar", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  myVar = testcall(1, 2)\n"

    code_text = pytest.generate_testvar("testcall", ["1"], "myVar", 0)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "myVar = testcall(1)\n"

def test006_pytest_generate_expect_equal():
    """!
    @brief Test GenerateName class generate_expect_equal method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_equal("a", "b")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert a == b\n"

    code_text = pytest.generate_expect_equal("left", "right", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert left == right\n"

def test007_pytest_generate_expect_true():
    """!
    @brief Test GenerateName class generate_expect_true method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_true("condition")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert bool(condition) == True\n"

    code_text = pytest.generate_expect_true("x > 0", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert bool(x > 0) == True\n"

def test008_pytest_generate_expect_false():
    """!
    @brief Test GenerateName class generate_expect_false method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_false("condition")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert bool(condition) == False\n"

    code_text = pytest.generate_expect_false("x > 0", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert bool(x > 0) == False\n"

def test009_pytest_generate_expect_ne():
    """!
    @brief Test GenerateName class generate_expect_ne method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_ne("a", "b")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert a != b\n"

    code_text = pytest.generate_expect_ne("left", "right", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert left != right\n"

def test010_pytest_generate_expect_none():
    """!
    @brief Test GenerateName class generate_expect_null method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_none("val")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert val is None\n"

    code_text = pytest.generate_expect_none("myPointer", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert myPointer is None\n"

def test011_pytest_generate_expect_notnone():
    """!
    @brief Test GenerateName class generate_expect_notnull method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_not_none("ptr")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert ptr is not None\n"

    code_text = pytest.generate_expect_not_none("myPointer", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert myPointer is not None\n"

def test012_pytest_generate_expect_instance():
    """!
    @brief Test GenerateName class generate_expect_throw method
    """
    # Create a GenerateName object
    pytest = PyTestHelper()
    code_text = pytest.generate_expect_instance("val", "TestClass")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    assert isinstance(val, TestClass)\n"

    code_text = pytest.generate_expect_instance("tstval", "MyException", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  assert isinstance(tstval, MyException)\n"
