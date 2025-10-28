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

import re

from code_tools_grocsoftware.base.json_language_list import LanguageDescriptionList

from code_tools_grocsoftware.base.doxygen_gen_tools import PyDoxyCommentGenerator
from code_tools_grocsoftware.base.param_return_tools import ParamRetDict

from code_tools_grocsoftware.python_gen.gen_name import GeneratePythonName as GenerateName
from code_tools_grocsoftware.python_gen.pytest_helper import PyTestHelper
from code_tools_grocsoftware.python_gen.file_gen_base import GeneratePythonFileHelper

class LangSelectFunctionGenerator(GeneratePythonFileHelper):
    """!
    Methods for Linux language select function generation
    """
    def __init__(self, base_class_name:str, lang_data:LanguageDescriptionList):
        """!
        @brief LinuxLangSelectFunctionGenerator constructor
        @param base_class_name {str} Base class name
        @param lang_data {LanguageDescriptionList} Language json data
        """
        super().__init__()

        desc = "Local language identification"
        retdesc = base_class_name+"<lang> object based on OS local language"
        func_base_name = re.sub(r'(?<!^)(?=[A-Z])', '_', base_class_name).lower()

        ## Base class name for class definition generations
        self.base_class_name = base_class_name

        ## Name generator object
        self.name_gen = GenerateName(self.base_class_name)

        ## Name of the linux language class dynamic allocation function
        self.select_function_name = "get_local_"+func_base_name

        ## Dynamic allocation function input parameter dictionary list
        self.param_dict_list = [ParamRetDict.build_param_dict("langid",
                                                              "string",
                                                              desc)]

        ## Python return type for the language selection static function
        self.base_intf_ret_ptr_type = self.base_class_name

        ## Python ParamRetDict return dictionary for the language selection static function
        self.base_intf_ret_ptr_dict = ParamRetDict.build_return_dict(self.base_class_name,
                                                                     retdesc)

        ## Json language data list object
        self.lang_json_data = lang_data

        ## Unit test helper class
        self.unit_test_gen = PyTestHelper()

        ## Python Doxygen comment generator
        self.doxy_comment_gen = PyDoxyCommentGenerator()

    def _gen_make_return_statement(self, class_mod:str = None)->str:
        """!
        @brief Generate a language select return statement
        @param class_mod {string} Language name of the final parser string object
        @return string cpp code
        """
        ret_line = "return "
        ret_line += self.name_gen.gen_class_name(class_mod)
        ret_line += "()\n"
        return ret_line

    def get_function_name(self)->str:
        """!
        @brief Return the selection function name
        @return string - Selection function name
        """
        return self.select_function_name

    def gen_function_define(self)->list:
        """!
        @brief Get the function declaration string for the given name
        @return string list - Function comment block and declaration start
        """
        desc = "Determine the correct local language class from the input LANG environment setting"
        code_list = self.define_function_with_decorations(self.select_function_name,
                                                          desc,
                                                          self.param_dict_list,
                                                          self.base_intf_ret_ptr_dict)
        return code_list

    def gen_function_end(self)->str:
        """!
        @brief Get the function declaration string for the given name
        @return string - Function close with comment
        """
        return self.end_function(self.select_function_name)

    def gen_function(self)->list:
        """!
        @brief Generate the function body text
        @return list - Function body string list
        """
        # Generate the #if and includes
        function_body = []

        # Generate function doxygen comment and start
        function_body.extend(self.gen_function_define())

        # Start function body generation
        body_indent = "".rjust(self.level_tab_size, " ")
        param_name = ParamRetDict.get_param_name(self.param_dict_list[0])
        local_varname = "lang"
        comment = self.comment_gen.generate_single_line_comment("Break the string into its components")
        function_body.append(body_indent+comment+"\n")
        function_body.append(body_indent+local_varname+" = "+param_name+"[0][:2]\n\n")

        # Generate if/else if chain for each language in the dictionary
        if_indent = body_indent+"".rjust(self.level_tab_size, " ")
        comment = self.comment_gen.generate_single_line_comment("Determine the language")
        function_body.append(body_indent+comment+"\n")

        first_check = True
        for lang_name in self.lang_json_data.get_language_list():
            lang_code, _ = self.lang_json_data.get_language_data(lang_name)
            ifline = ""
            if first_check:
                ifline += "if "
                first_check = False
            else:
                ifline += "elif "

            ifline += local_varname
            ifline += " == \""
            ifline += lang_code
            ifline += "\":\n"

            function_body.append(body_indent+ifline)
            function_body.append(if_indent+self._gen_make_return_statement(lang_name))

        # Add the final else (unknown language) case
        default_lang, _ = self.lang_json_data.get_default_data()
        function_body.append(body_indent+"else:\n")
        comment = self.comment_gen.generate_single_line_comment("unknown language code, " \
                                                                "use default language")
        function_body.append(if_indent+comment+"\n")
        function_body.append(if_indent+self._gen_make_return_statement(default_lang))

        # Complete the function
        function_body.append(self.gen_function_end())
        return function_body

    def gen_return_function_call(self, indent:int = 4)->list:
        """!
        @brief Generate the call code for the linux dynamic lang selection function
        @param indent {number} Code indentation spaces
        @return list of strings Formatted code lines
        """
        indent_text = "".rjust(indent, " ")
        local_var_name = "langid"

        function_body = []
        comment = self.comment_gen.generate_single_line_comment("Get the local code")

        function_body.append(indent_text+comment+"\n")
        function_body.append(indent_text+local_var_name+" = locale.getdefaultlocale()\n")

        do_call = indent_text
        do_call += "return "
        do_call += self.select_function_name
        do_call += "("
        do_call += local_var_name
        do_call += ")\n"
        function_body.append(do_call)

        return function_body

    def _gen_unittest_test(self, test_name:str, locale_langid:str,
                           expected_iso:str, get_iso_method:str,
                           expected_intf_type:str)->list:
        """!
        @brief Generate single selection function unit test instance

        @param test_name {string} Name of the test
        @param locale_langid {string} Environment string value to send to the select function
        @param expected_iso {string} Expected ISO return code for the test variable
        @param get_iso_method {string} Name of the ParserStringListInterface return ISO code method
        @param expected_intf_type {string} Name of the interface class

        @return list of strings - Generate python code
        """
        body_indent = "".rjust(self.level_tab_size, " ")

        test_var = "test_var"
        test_params = ["'"+locale_langid+"'"]
        test_var_test = test_var+"."+get_iso_method+"()"

        test_body = self.unit_test_gen.generate_test_case_open(test_name,
                                                               "select")

        comment = self.comment_gen.generate_single_line_comment("Generate " \
                                                                       "the test " \
                                                                       "language string " \
                                                                       "object")
        test_body.append(body_indent+comment+"\n")
        test_body.append(self.unit_test_gen.generate_testvar(self.select_function_name,
                                                             test_params,
                                                             test_var,
                                                             self.level_tab_size))
        test_body.append("    \n") # whitespace for readability
        test_body.append(self.unit_test_gen.generate_expect_instance(test_var,
                                                                     expected_intf_type,
                                                                     self.level_tab_size))
        test_body.append(self.unit_test_gen.generate_expect_equal("\""+expected_iso+"\"",
                                                                  test_var_test,
                                                                  self.level_tab_size))
        return test_body

    def gen_import_definition(self, importpath:str)->str:
        """!
        @brief Return the external function definition
        @param importpath {string} Import path
        @return string - External function definition line
        """
        extern_def = "from "
        extern_def += importpath
        extern_def += " import "
        extern_def += self.select_function_name
        extern_def += "\n"
        return extern_def

    def gen_import_entry(self, base_import_path:str="")->tuple:
        """!
        @brief Return the external function definition
        @param base_import_path {string} Base import path
        @return tuple - External function definition data
        """
        return (self.select_function_name, base_import_path+"."+self.name_gen.gen_base_file_name())

    def gen_unit_test(self, get_iso_method:str, importpath:str)->list:
        """!
        @brief Generate all unit tests for the selection function
        @param get_iso_method {string} Name of the ParserStringListInterface return ISO code method
        @param importpath {string} Import path
        @return list - Unittest text list
        """
        # Generate block start code
        unittest_block = []

        # Generate class imports
        for lang_name in self.lang_json_data.get_language_list():
            langpath, classname = self.name_gen.gen_import_name(importpath,
                                                                lang_name)
            unittest_block.append(self.gen_import(classname, langpath))

        # Generate the import for the function to test
        selectpath, _ = self.name_gen.gen_import_name(importpath)
        unittest_block.append(self.gen_import(self.select_function_name,
                                              selectpath))
        unittest_block.append("\n") # white space for readability

        # Generate the tests
        for lang_name in self.lang_json_data.get_language_list():
            lang_code, region_list = self.lang_json_data.get_language_data(lang_name)
            iso_code = self.lang_json_data.get_iso_code_data(lang_name)

            for region in region_list:
                # Generate test for each region of known language
                locale_langid = lang_code+"_"+region+".UTF-8"
                test_name = lang_code.lower()+"_"+region.lower()
                test_body = self._gen_unittest_test(test_name,
                                                    locale_langid,
                                                    iso_code,
                                                    get_iso_method,
                                                    self.name_gen.gen_class_name(lang_name))
                unittest_block.extend(test_body)
                unittest_block.append("\n") # whitespace for readability

            # Generate test for unknown region of known language
            unkn_region_tst_name = lang_name.lower()+"_unknown_region"
            unkn_region_env = lang_code+"_XX.UTF-8"
            unkn_region_body = self._gen_unittest_test(unkn_region_tst_name,
                                                       unkn_region_env,
                                                       iso_code,
                                                       get_iso_method,
                                                       self.name_gen.gen_class_name(lang_name))
            unkn_region_body.append("\n") # whitespace for readability
            unittest_block.extend(unkn_region_body)

        # Generate test for unknown region of unknown language and expect default
        default_lang, default_iso_code = self.lang_json_data.get_default_data()
        unknown_lang_body = self._gen_unittest_test("unknown_language",
                                                "xx_XX.UTF-8",
                                                default_iso_code,
                                                get_iso_method,
                                                self.name_gen.gen_class_name(default_lang))
        unittest_block.extend(unknown_lang_body)

        # Generate block end code
        return unittest_block

    def gen_unittest_function_call(self, check_var_name:str, indent:int = 4)->list:
        """!
        @brief Generate the call code for the linux dynamic lang selection unit test
        @param check_var_name {string} Unit test expected variable name
        @param indent {number} Code indentation spaces
        @return list of strings Formatted code lines
        """
        indent_text = "".rjust(indent, " ")
        local_var_name = "langid"

        get_param =  indent_text
        get_param += local_var_name
        get_param += " = local.getdefaultlocale()\n"

        do_call = indent_text
        do_call += check_var_name
        do_call += " = "
        do_call += self.select_function_name
        do_call += "("
        do_call += local_var_name
        do_call += ")\n"

        return [get_param, do_call]

    def get_unittest_file_name(self)->str:
        """!
        @return str - Unit test python file name
        """
        return "test_"+self.get_function_name()+".py"
