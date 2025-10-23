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

from code_tools_grocsoftware.cpp_gen.gtest_helper import GTestHelper
from code_tools_grocsoftware.base.doxygen_gen_tools import CDoxyCommentGenerator

def test001_gtest_name():
    """!
    @brief Test GenerateName class
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    assert gtest is not None
    assert isinstance(gtest, GTestHelper)
    assert hasattr(gtest, "doxygen")
    assert isinstance(gtest.doxygen, CDoxyCommentGenerator)

def test002_gtest_test_case_open():
    """!
    @brief Test GenerateName class generate_test_case_open method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_test_case_open("MyTestCase", "MyTest")
    assert code_text is not None
    assert isinstance(code_text, list)
    assert len(code_text) > 0
    assert code_text[0].startswith("/**")
    assert code_text[1].startswith(" * @brief Test case MyTestCase, test MyTest")
    assert code_text[2].startswith(" */")
    assert code_text[3] == "TEST(MyTestCase, MyTest)\n"
    assert code_text[4] == "{\n"

def test003_gtest_test_case_close():
    """!
    @brief Test GenerateName class generate_test_case_close method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_test_case_close()
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "}\n"

def test004_gtest_class_testvar():
    """!
    @brief Test GenerateName class generate_class_testvar method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_class_testvar("MyClass", [], "myVar", 4)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    MyClass myVar;\n"

    code_text = gtest.generate_class_testvar("MyClass", ["1", "2"], "myVar", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  MyClass myVar(1, 2);\n"

    code_text = gtest.generate_class_testvar("MyClass", ["1"], "myVar", 0)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "MyClass myVar(1);\n"

def test005_gtest_testvar():
    """!
    @brief Test GenerateName class generate_testvar method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_testvar("testcall", [], "ptr", "myVar", 4)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    ptr myVar = testcall();\n"

    code_text = gtest.generate_testvar("testcall", ["1", "2"], "int", "myVar", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  int myVar = testcall(1, 2);\n"

    code_text = gtest.generate_testvar("testcall", ["1"], "string", "myVar", 0)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "string myVar = testcall(1);\n"

def test006_gtest_generate_expect_equal():
    """!
    @brief Test GenerateName class generate_expect_equal method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_equal("a", "b")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_EQ(a, b);\n"

    code_text = gtest.generate_expect_equal("left", "right", True, 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_STREQ(left, right);\n"

def test007_gtest_generate_expect_true():
    """!
    @brief Test GenerateName class generate_expect_true method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_true("condition")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_TRUE(condition);\n"

    code_text = gtest.generate_expect_true("x > 0", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_TRUE(x > 0);\n"

def test008_gtest_generate_expect_false():
    """!
    @brief Test GenerateName class generate_expect_false method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_false("condition")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_FALSE(condition);\n"

    code_text = gtest.generate_expect_false("x > 0", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_FALSE(x > 0);\n"

def test009_gtest_generate_expect_ne():
    """!
    @brief Test GenerateName class generate_expect_ne method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_ne("a", "b")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_NE(a, b);\n"

    code_text = gtest.generate_expect_ne("left", "right", True, 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_STRNE(left, right);\n"

def test010_gtest_generate_expect_null():
    """!
    @brief Test GenerateName class generate_expect_null method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_null("ptr")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_EQ(ptr, nullptr);\n"

    code_text = gtest.generate_expect_null("myPointer", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_EQ(myPointer, nullptr);\n"

def test011_gtest_generate_expect_notnull():
    """!
    @brief Test GenerateName class generate_expect_notnull method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_not_null("ptr")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_NE(ptr, nullptr);\n"

    code_text = gtest.generate_expect_not_null("myPointer", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_NE(myPointer, nullptr);\n"

def test012_gtest_generate_expect_throw():
    """!
    @brief Test GenerateName class generate_expect_throw method
    """
    # Create a GenerateName object
    gtest = GTestHelper()
    code_text = gtest.generate_expect_throw("code", "ExceptionType")
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "    EXPECT_THROW(code, ExceptionType);\n"

    code_text = gtest.generate_expect_throw("doSomething()", "MyException", 2)
    assert code_text is not None
    assert isinstance(code_text, str)
    assert code_text == "  EXPECT_THROW(doSomething(), MyException);\n"
