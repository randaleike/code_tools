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

from datetime import date

from code_tools_grocsoftware.base.param_return_tools import ParamRetDict
from code_tools_grocsoftware.python_gen.file_gen_base import GeneratePythonFileHelper
from code_tools_grocsoftware.python_gen.string_class_tools import BasePythonStringClassGenerator
from tests.mock_eula import MockEulaText

# pylint: disable=protected-access

class TestClass01StringClass:
    """!
    @brief Unit test for the BasePythonStringClassGenerator class
    """
    def test001_constructor_default(self):
        """!
        @brief Test constructor, default input
        """
        test_obj = BasePythonStringClassGenerator()

        assert test_obj.base_class_name == "BaseClass"
        assert test_obj.base_intf_ret_ptr_type == "BaseClass"
        desc = "BaseClass<lang> based on OS local language"
        assert test_obj.base_intf_ret_ptr_dict == ParamRetDict.build_return_dict('BaseClass',
                                                                                 desc)
        assert test_obj.auto_tool_name == test_obj.__class__.__name__+"v0.0.0"
        assert test_obj.group_name == "LocalLanguageSelection"

        assert test_obj.group_desc == "Local language detection and selection utility"
        assert test_obj.declare_indent == 4
        assert test_obj.function_indent == 8

    def test002_constructor_basic(self):
        """!
        @brief Test constructor
        """
        test_obj = BasePythonStringClassGenerator("TestBaseClass")

        assert test_obj.base_class_name == "TestBaseClass"
        assert test_obj.base_intf_ret_ptr_type == "TestBaseClass"
        desc = "TestBaseClass<lang> based on OS local language"
        assert test_obj.base_intf_ret_ptr_dict == ParamRetDict.build_return_dict('TestBaseClass',
                                                                                 desc)
        assert test_obj.auto_tool_name == test_obj.__class__.__name__+"v0.0.0"
        assert test_obj.group_name == "LocalLanguageSelection"

        assert test_obj.group_desc == "Local language detection and selection utility"
        assert test_obj.declare_indent == 4
        assert test_obj.function_indent == 8

    def test003_get_types(self):
        """!
        @brief Test _get_string_type, _get_char_type and _get_str_stream_type
        """
        test_obj = BasePythonStringClassGenerator()
        assert test_obj._get_string_type() == test_obj.type_xlation_dict['string']
        assert test_obj._get_char_type() == test_obj.type_xlation_dict['string']
        assert test_obj._get_str_stream_type() == test_obj.type_xlation_dict['string']

    def test004_gen_make_ptr_return_statement(self):
        """!
        @brief Test _gen_make_ptr_return_statement
        """
        test_obj = BasePythonStringClassGenerator()
        exp_ret1 = "return BaseClass()\n"
        exp_ret2 = "return BaseClassOompa()\n"
        assert test_obj._gen_make_return_statement() == exp_ret1
        assert test_obj._gen_make_return_statement("oompa") == exp_ret2

    def test006_generate_file_header(self):
        """!
        @brief Test _generate_file_header
        """
        eula_data = MockEulaText()

        test_obj = BasePythonStringClassGenerator()
        current_year = date.today().year
        str_list = test_obj._generate_file_header(eula_data, "Tester")
        assert len(str_list) == 10
        assert str_list[0] == "#-----------------------------------------------------------" \
                              "--------------------\n"
        assert str_list[1] == "# Copyright (c) "+str(current_year)+" Tester\n"
        assert str_list[2] == "# \n"
        assert str_list[3] == "# Mock EULA\n"
        assert str_list[4] == "# \n"
        assert str_list[5] == "# Mock EULA text\n"
        assert str_list[6] == "# \n"
        expected = "# This file was autogenerated by "+test_obj.auto_tool_name+" do not edit\n"
        assert str_list[7] == expected
        assert str_list[8] == "# \n"
        assert str_list[9] == "#---------------------------------------------------------" \
                               "----------------------\n"

    def test013_write_method_min(self):
        """!
        @brief Test write_method, minimum
        """
        test_obj = BasePythonStringClassGenerator()
        c_gen = GeneratePythonFileHelper()
        return_dict = ParamRetDict.build_return_dict('string', "Return description")
        str_list = test_obj.write_method("TestMethod",
                                         "Test method description",
                                         [],
                                         return_dict)

        expected_list = c_gen.declare_function_with_decorations("TestMethod",
                                                            "Test method description",
                                                            [],
                                                            return_dict,
                                                            test_obj.declare_indent,
                                                            True)
        assert len(str_list) == len(expected_list)
        for index, expected_str in enumerate(expected_list):
            assert str_list[index] == expected_str

    def test014_write_method_min_with_doxygen(self):
        """!
        @brief Test write_method, minimum with doxygen
        """
        test_obj = BasePythonStringClassGenerator()
        c_gen = GeneratePythonFileHelper()
        return_dict = ParamRetDict.build_return_dict('string', "Return description")
        str_list = test_obj.write_method("TestMethod",
                                         "Test method description",
                                         [],
                                         return_dict,
                                         None,
                                         False)
        expected_list = c_gen.declare_function_with_decorations("TestMethod",
                                                            "Test method description",
                                                            [],
                                                            return_dict,
                                                            test_obj.declare_indent)
        assert len(str_list) == len(expected_list)
        for index, expected_str in enumerate(expected_list):
            assert str_list[index] == expected_str

    def test015_write_method_with_prefix(self):
        """!
        @brief Test write_method, with prefix
        """
        test_obj = BasePythonStringClassGenerator()
        c_gen = GeneratePythonFileHelper()
        return_dict = ParamRetDict.build_return_dict('string', "Return description")
        str_list = test_obj.write_method("TestMethod",
                                         "Test method description",
                                         [],
                                         return_dict,
                                         "@staticmethod")

        expected_list = c_gen.declare_function_with_decorations("TestMethod",
                                                            "Test method description",
                                                            [],
                                                            return_dict,
                                                            test_obj.declare_indent,
                                                            True,
                                                            "@staticmethod")
        assert len(str_list) == len(expected_list)
        for index, test_str in enumerate(str_list):
            assert test_str == expected_list[index]

    def test016_write_method_with_postfix(self):
        """!
        @brief Test write_method, with postfix
        """
        test_obj = BasePythonStringClassGenerator()
        c_gen = GeneratePythonFileHelper()
        return_dict = ParamRetDict.build_return_dict('string', "Return description")
        param_dict = ParamRetDict.build_param_dict("foo", "integer", "Integer description")
        str_list = test_obj.write_method("TestMethod",
                                         "Test method description",
                                         [param_dict],
                                         return_dict)

        expected_list = c_gen.declare_function_with_decorations("TestMethod",
                                                            "Test method description",
                                                            [param_dict],
                                                            return_dict,
                                                            test_obj.declare_indent,
                                                            True)
        #assert len(str_list) == len(expected_list)
        for index, expected_str in enumerate(expected_list):
            assert str_list[index] == expected_str

    def test017_write_method_with_postfix_only(self):
        """!
        @brief Test write_method, with postfix
        """
        test_obj = BasePythonStringClassGenerator()
        c_gen = GeneratePythonFileHelper()
        return_dict = ParamRetDict.build_return_dict('string', "Return description")
        param_list = []
        str_list = test_obj.write_method("TestMethod",
                                         "Test method description",
                                         param_list,
                                         return_dict)

        expected_list = c_gen.declare_function_with_decorations("TestMethod",
                                                            "Test method description",
                                                            param_list,
                                                            return_dict,
                                                            test_obj.declare_indent,
                                                            True)
        #assert len(str_list) == len(expected_list)
        for index, expected_str in enumerate(expected_list):
            assert str_list[index] == expected_str

# pylint: enable=protected-access
