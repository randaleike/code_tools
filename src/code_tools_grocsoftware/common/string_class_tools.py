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

from code_tools_grocsoftware.base.param_return_tools import ParamRetDict
from code_tools_grocsoftware.base.eula import EulaText

from code_tools_grocsoftware.cpp_gen.file_gen_base import GenerateCppFileHelper
from code_tools_grocsoftware.cpp_gen.gtest_helper import GTestHelper
from code_tools_grocsoftware.base.comment_gen_tools import CCommentGenerator
from code_tools_grocsoftware.base.doxygen_gen_tools import CDoxyCommentGenerator

from code_tools_grocsoftware.python_gen.file_gen_base import GeneratePythonFileHelper
from code_tools_grocsoftware.python_gen.pytest_helper import PyTestHelper
from code_tools_grocsoftware.base.comment_gen_tools import PyCommentGenerator
from code_tools_grocsoftware.base.doxygen_gen_tools import PyDoxyCommentGenerator

from code_tools_grocsoftware.typescript_gen.file_gen_base import GenerateTypescriptFileHelper
from code_tools_grocsoftware.typescript_gen.jest_helper import JestHelper
from code_tools_grocsoftware.base.comment_gen_tools import TsCommentGenerator
from code_tools_grocsoftware.base.doxygen_gen_tools import TsDoxyCommentGenerator

from code_tools_grocsoftware.common.gen_name import GenerateNames

class BaseStringClassGenerator():
    """!
    Base string class generation class
    """
    def __init__(self, prog_lang:str,
                 base_class_name:str = "BaseClass",
                 dynamic_compile_switch:str = "DYNAMIC_INTERNATIONALIZATION",
                 version:str = "v0.0.0"):
        """!
        @brief BaseCppStringClassGenerator constructor
        @param prog_lang {str} Programming langage
        @param base_class_name {string} Base class name for class definition generation
        @param dynamic_compile_switch {string} Dynamic language selection compile switch
        @param version {string} Version string
        """

        ## Base class name for class definition generations
        self.base_class_name = base_class_name

        ## Dynamic compile switch name for generation
        self.dynamic_compile_switch = dynamic_compile_switch

        ## Dynamic compile switch name for generation #if text
        self.if_dynamic_defined = "defined("+self.dynamic_compile_switch+")"

        ## CPP return type for the language selection static function
        self.base_intf_ret_ptr_type = "std::shared_ptr<"+self.base_class_name+">"

        ## CPP ParamRetDict return dictionary for the language selection static function
        retdesc = "Shared pointer to "+self.base_class_name+"<lang> based on OS local language"
        self.base_intf_ret_ptr_dict = ParamRetDict.build_return_dict('sharedptr', retdesc)

        ## Autogeneration tool name
        self.auto_tool_name = str(self.__class__.__name__)+version

        ## Doxygen group name
        self.group_name = "LocalLanguageSelection"

        ## Doxygen group description
        self.group_desc = "Local language detection and selection utility"

        ## Default class method/variable declaration indentation
        self.declare_indent = 8

        ## Default method/function body indentation
        self.function_indent = 4

        ## Name generator class
        self.name_gen = GenerateNames(base_class_name, prog_lang)

        ## Test helper class
        self.test_gen = None

        ## Code heler class
        self.code_gen = None

        ## Code comment generator class
        self.comment_gen = None

        ## Doxygen comment generator class
        self.doxy_comment_gen = None

        if prog_lang.lower() == 'cpp':

            self.code_gen = GenerateCppFileHelper()
            self.comment_gen = CCommentGenerator(80)
            self.doxy_comment_gen = CDoxyCommentGenerator()
            self.test_gen = GTestHelper()

            # Add the specialty types
            self.declare_indent = 8  # Default class method declaration indentation
            self.code_gen.add_xlate_name('LANGID', "LANGID")
            self.code_gen.add_xlate_name('sharedptr', "std::shared_ptr<"+self.base_class_name+">")

        elif prog_lang.lower() == 'python':
            self.declare_indent = 4 # Default class method declaration indentation
            self.code_gen = GeneratePythonFileHelper()
            self.comment_gen = PyCommentGenerator(80)
            self.doxy_comment_gen = PyDoxyCommentGenerator()
            self.test_gen = PyTestHelper()

        elif prog_lang.lower() == 'typescript':
            self.declare_indent = 4 # Default class method declaration indentation
            self.code_gen = GenerateTypescriptFileHelper()
            self.comment_gen = TsCommentGenerator(80)
            self.doxy_comment_gen = TsDoxyCommentGenerator()
            self.test_gen = JestHelper()

    def _get_string_type(self)->str:
        """!
        @brief Return the string type
        @return string - CPP string typ-e definition
        """
        return self.code_gen.get_string_type()

    def _get_char_type(self)->str:
        """!
        @brief Return the character type
        @return string - CPP character type definition
        """
        return self.code_gen.get_char_type()

    def _get_str_stream_type(self)->str:
        """!
        @brief Return the string stream type
        @return string - CPP string stream type definition
        """
        return self.code_gen.get_str_stream_type()

    def _gen_make_ptr_return_statement(self, lang_name:str = None)->str:
        """!
        @brief Generate a language select return statement
        @param class_mod {string} Language name of the final parser string object
        @return string cpp code
        """
        if lang_name is not None:
            class_name = self.base_class_name+lang_name.capitalize()
        else:
            class_name = self.base_class_name

        ret_line = self.code_gen.gen_make_shared_ptr_return_statement(class_name)
        return ret_line

    def _generate_file_header(self, eula:EulaText, owner:str='Unknown',
                              create_date:int=None)->list:
        """!
        @brief Generate the boiler plate file header with copyright and eula
        @return list - List of strings for the header
        """
        return self.code_gen.generate_generic_file_header(eula, owner, create_date,
                                                    self.auto_tool_name)

    def gen_h_fname(self, lang_name:str = None)->str:
        """!
        @brief Generate the include file name based on the class and language names
        @return string - include file name
        """
        if lang_name is not None:
            retstr = self.base_class_name+lang_name.capitalize()+".h"
        else:
            retstr = self.base_class_name+".h"
        return retstr

    def gen_cpp_fname(self, lang_name:str = None)->str:
        """!
        @brief Generate the source file name based on the class and language names
        @return string - source file name
        """
        if lang_name is not None:
            retstr = self.base_class_name+lang_name.capitalize()+".cpp"
        else:
            retstr = self.base_class_name+".cpp"
        return retstr

    def gen_unittest_fname(self, lang_name:str = None)->str:
        """!
        @brief Generate the unittest source file name based on the class and language names
        @return string - unittest source file name
        """
        if lang_name is not None:
            retstr = self.base_class_name+lang_name.capitalize()+"_test.cpp"
        else:
            retstr = self.base_class_name+"_test.cpp"
        return retstr

    def gen_unittest_target_name(self, lang_name:str = None)->str:
        """!
        @brief Generate the unittest target class name based on the class and language names
        @return string - unittest target class name
        """
        if lang_name is not None:
            retstr = self.base_class_name+lang_name.capitalize()+"_test"
        else:
            retstr = self.base_class_name+"_test"
        return retstr

    def gen_mock_h_fname(self, lang_name:str = None)->str:
        """!
        @brief Generate the mock include file name based on the class and language names
        @return string - mock include file name
        """
        if lang_name is not None:
            retstr = "mock_"+self.base_class_name+lang_name.capitalize()+".h"
        else:
            retstr = "mock_"+self.base_class_name+".h"
        return retstr

    def gen_mock_cpp_fname(self, lang_name:str = None)->str:
        """!
        @brief Generate the mock source file name based on the class and language names
        @return string - mock source file name
        """
        if lang_name is not None:
            retstr = "mock_"+self.base_class_name+lang_name.capitalize()+".cpp"
        else:
            retstr = "mock_"+self.base_class_name+".cpp"
        return retstr

    def write_method(self, method_name:str, method_desc:str,
                     method_params:list, return_dict:dict, prefix:str, postfix:str,
                     skip_doxygen_comment:bool = True, inline_code:list = None)->list:
        """!
        @brief Write the property method definitions

        @param method_name {string} Property method name
        @param method_desc {string} Property description for doxygen comment block
        @param method_params {list of dictionaries} Method input parameter definitions(s)
        @param return_dict {dictionary} Return data definition
        @param prefix {string} Method declaration prefix
        @param postfix {string} Method declaration postfix
        @param skip_doxygen_comment {boolean} True = skip doxygen method comment generation,
                                              False = generate doxygen method comment
        @param inline_code {list of strings} Inline code strings or None if there is no inline code

        @return list of strings
        """
        if len(method_params) == 0:
            if postfix is not None:
                postfix_final = "const " + postfix
            else:
                postfix_final = "const"
        else:
            postfix_final = postfix

        # Output final declaration
        decl_text = self.declare_function_with_decorations(method_name,
                                                        method_desc,
                                                        method_params,
                                                        return_dict,
                                                        self.declare_indent,
                                                        skip_doxygen_comment,
                                                        prefix,
                                                        postfix_final,
                                                        inline_code)

        return decl_text

    def write_mock_method(self, method_name:str, method_params:list,
                          return_dict:dict, postfix:str)->list:
        """!
        @brief Write the property method definitions

        @param method_name {string} Property method name
        @param method_params {list of dictionaries} Method input parameter definitions(s)
        @param return_dict {dictionary} Return data definition
        @param postfix {string} Method declaration postfix

        @return list of strings - Mock method declaration
        """
        # Translate the param data
        if len(method_params) == 0:
            if postfix is not None:
                postfix_final = "const, " + postfix
            else:
                postfix_final = "const"
        else:
            postfix_final = postfix

        # Output mock declaration
        decl_text = "".rjust(self.declare_indent, ' ')
        decl_text += "MOCK_METHOD("
        decl_text += self.declare_type(ParamRetDict.get_return_type(return_dict),
                                       ParamRetDict.get_param_type_mod(return_dict))
        decl_text += ", "
        decl_text += method_name
        decl_text += ", "

        # Add the parameters
        decl_text += self.gen_function_params(method_params)

        # Add the post fix data
        if postfix_final is not None:
            decl_text += ", ("
            decl_text += postfix_final
            decl_text += ")"

        # Close the MOCK_METHOD macro and out put to file
        decl_text += ");\n"
        return [decl_text]

    def generate_property_unittest(self, method:str, ut_section:str,
                                   ret_dict:dict, expected:list,
                                   param_data:list, is_text:bool = False)->list:
        """!
        @brief Generate the unit test for the input property method
        @param propertyMethod {string} Property function name
        @param ut_section {string} Unittest section name
        @param ret_dict {dictionary} Method return dictionary definition
        @param expected {list} Expected data
        @param param_data {list} Property parameter test value list
        @return list of strings - Test code to output
        """
        code_txt = []

        # Build testcase open and testvar
        code_txt.extend(self.gtestgen.generate_test_case_open(ut_section,
                                                              "fetch"+method))
        code_txt.append(self.gtestgen.generate_class_testvar(ut_section,
                                                             [],
                                                             "testvar",
                                                             self.level_tab_size))
        code_txt.append(self.gtestgen.generate_testvar("testvar."+method,
                                                       param_data,
                                                       self.gen_function_ret_type(ret_dict),
                                                       "output",
                                                       self.level_tab_size))

        # Build the test assertion
        is_list = ParamRetDict.is_mod_list(ParamRetDict.get_return_type_mod(ret_dict))
        if is_list:
            rhs = "output.pop_front()"
        else:
            rhs = "output"

        for item in expected:
            if is_text:
                rhs_post = ".c_str()"
                lhs = "\""+item+"\""
            else:
                rhs_post = ""
                lhs = str(item)

            code_txt.append(self.gtestgen.generate_expect_equal(lhs,
                                                                rhs+rhs_post,
                                                                is_text,
                                                                self.level_tab_size))

        # close testcase
        code_txt.append(self.gtestgen.generate_test_case_close())
        return code_txt

    def generate_translate_unittest(self, method:str, ut_section:str,
                                    ret_dict:dict, expected:str,
                                    param_data:list)->list:
        """!
        @brief Generate the unit test for the input property method
        @param method {string} Tranlated string generation function name
        @param ut_section {string} Unittest section name
        @param ret_dict {dictionary} Method return dictionary definition
        @param expected {string} Expected response data
        @param param_data {list} Tranlated string generation function parameter
                                 test value list
        @return list of strings - Test code to output
        """
        code_txt = []
        # Build testcase open and testvar
        code_txt.extend(self.gtestgen.generate_test_case_open(ut_section,
                                                              method))
        code_txt.append(self.gtestgen.generate_class_testvar(ut_section,
                                                             [],
                                                             "testvar",
                                                             self.level_tab_size))
        code_txt.append(self.gtestgen.generate_testvar("testvar."+method,
                                                       param_data,
                                                       self.gen_function_ret_type(ret_dict),
                                                       "output",
                                                       self.level_tab_size))

        # Build the test assertion
        rhs = "output.c_str()"
        code_txt.append(self.gtestgen.generate_expect_equal('"'+expected+'"',
                                                            rhs,
                                                            True,
                                                            self.level_tab_size))

        # close testcase
        code_txt.append(self.gtestgen.generate_test_case_close())
        return code_txt
