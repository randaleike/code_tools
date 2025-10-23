"""@package langstringautogen
Utility to automatically generate language strings using google translate api
for a language string generation library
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
from code_tools_grocsoftware.base.doxygen_gen_tools import CDoxyCommentGenerator

class GTestHelper:
    """Helper class for generating gtest code"""

    def __init__(self):
        """!
        @brief Constructor
        """
        ## doxygen comment generator
        self.doxygen = CDoxyCommentGenerator()

    def generate_test_case_open(self, test_case_name:str, test_name:str)->list[str]:
        """!
        @brief Generate a gtest test case declaration
        @param test_case_name Name of the test case
        @param test_name Name of the test
        @return The gtest test case declaration string
        """
        code_text = []
        desc = f"Test case {test_case_name}, test {test_name}"
        code_text.extend(self.doxygen.gen_doxy_method_comment(desc,
                                                              []))
        code_text.append(f"TEST({test_case_name}, {test_name})\n")
        code_text.append("{\n")
        return code_text

    def generate_test_case_close(self)->str:
        """!
        @brief Generate a gtest test case closing brace
        @return The gtest test case closing brace string
        """
        return "}\n"

    def _gen_param_list(self, param_list:list)->str:
        """!
        @brief Generate a parameter list string from a list of parameters
        @param param_list List of parameters
        @return The parameter list string
        """
        param_str = "("
        if (len(param_list) != 0) and (param_list is not None):
            param_prefix = ""
            for param in param_list:
                param_str += f"{param_prefix}{param}"
                param_prefix = ", "
        param_str += ")"

        return param_str

    def generate_class_testvar(self, class_name:str,
                               param_list:list,
                               testvar_name:str="testvar",
                               indent:int = 4)->str:
        """!
        @brief Generate a gtest test fixture declaration
        @param class_name {str} Name of the test class
        @param param_list {list} List of parameters for the test class
        @param testvar_name {str} Name of the test variable
        @param indent {int} Indentation level
        @return The gtest test class construction
        """
        body_indent = "".rjust(indent, ' ')
        param_call = self._gen_param_list(param_list)
        if len(param_list) == 0:
            code_text = f"{body_indent}{class_name} {testvar_name};\n"
        else:
            code_text = f"{body_indent}{class_name} {testvar_name}{param_call};\n"

        return code_text

    def generate_testvar(self, testcall:str,
                         param_list:list,
                         testvar_type:str,
                         testvar_name:str,
                         indent:int=4)->str:
        """!
        @brief Generate a gtest test fixture declaration
        @param testcall {str} Name of the test call
        @param param_list {list} List of parameters for the test class
        @param testvar_type {str} Type of the test variable
        @param testvar_name {str} Name of the test variable
        @param indent {int} Indentation level
        @return The gtest test class construction
        """
        param_call = self._gen_param_list(param_list)
        code_text = f"{testvar_type} {testvar_name} = {testcall}{param_call};\n"
        body_indent = "".rjust(indent, ' ')

        return body_indent+code_text

    def generate_expect_equal(self, lhs:str, rhs:str,
                              istext:bool = False,
                              indent:int=4)->str:
        """!
        @brief Generate a gtest expect equal statement
        @param lhs Left hand side of the equality
        @param rhs Right hand side of the equality
        @param istext True if the values are text strings, false if they are numeric
        @param indent {int} Indentation level
        @return The gtest expect equal statement string
        """
        body_indent = "".rjust(indent, ' ')
        if istext:
            expectstr = f'EXPECT_STREQ({lhs}, {rhs});\n'
        else:
            expectstr = f'EXPECT_EQ({lhs}, {rhs});\n'
        return body_indent+expectstr

    def generate_expect_true(self, condition:str, indent:int=4)->str:
        """!
        @brief Generate a gtest expect true statement
        @param condition The condition to be true
        @param indent {int} Indentation level
        @return The gtest expect true statement string
        """
        body_indent = "".rjust(indent, ' ')
        return body_indent+f'EXPECT_TRUE({condition});\n'

    def generate_expect_false(self, condition:str, indent:int=4)->str:
        """!
        @brief Generate a gtest expect false statement
        @param condition The condition to be false
        @param indent {int} Indentation level
        @return The gtest expect false statement string
        """
        body_indent = "".rjust(indent, ' ')
        return body_indent+f'EXPECT_FALSE({condition});\n'

    def generate_expect_ne(self, lhs:str, rhs:str,
                           istext:bool = False, indent:int=4)->str:
        """!
        @brief Generate a gtest expect not equal statement
        @param lhs Left hand side of the inequality
        @param rhs Right hand side of the inequality
        @param istext True if the values are text strings, false if they are numeric
        @param indent {int} Indentation level
        @return The gtest expect not equal statement string
        """
        body_indent = "".rjust(indent, ' ')
        if istext:
            return body_indent+f'EXPECT_STRNE({lhs}, {rhs});\n'
        else:
            return body_indent+f'EXPECT_NE({lhs}, {rhs});\n'

    def generate_expect_null(self, ptr:str, indent:int=4)->str:
        """!
        @brief Generate a gtest expect null statement
        @param ptr The pointer to be null
        @param indent {int} Indentation level
        @return The gtest expect null statement string
        """
        body_indent = "".rjust(indent, ' ')
        return body_indent+f'EXPECT_EQ({ptr}, nullptr);\n'

    def generate_expect_not_null(self, ptr:str, indent:int=4)->str:
        """!
        @brief Generate a gtest expect not null statement
        @param ptr The pointer to be not null
        @param indent {int} Indentation level
        @return The gtest expect not null statement string
        """
        body_indent = "".rjust(indent, ' ')
        return body_indent+f'EXPECT_NE({ptr}, nullptr);\n'

    def generate_expect_throw(self, statement:str,
                              exception_type:str, indent:int=4)->str:
        """!
        @brief Generate a gtest expect throw statement
        @param statement The statement to be executed
        @param exception_type The type of exception expected to be thrown
        @param indent {int} Indentation level
        @return The gtest expect throw statement string
        """
        body_indent = "".rjust(indent, ' ')
        return body_indent+f'EXPECT_THROW({statement}, {exception_type});\n'

    def gen_unittest_main(self, level_tab_size:int=4)->list:
        """!
        @brief Generate the unittest main function
        @param level_tab_size Indentation level
        @return list - List of code strings
        """
        bodyindent = "".rjust(level_tab_size, " ")
        code_main = []
        code_main.append("int main(int argc, char **argv)\n")
        code_main.append("{\n")
        code_main.append(bodyindent+"::testing::InitGoogleTest(&argc, argv);\n")
        code_main.append(bodyindent+"return RUN_ALL_TESTS();\n")
        code_main.append("}\n")
        return code_main
