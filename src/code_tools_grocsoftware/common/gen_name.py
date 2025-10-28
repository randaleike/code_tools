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

from code_tools_grocsoftware.cpp_gen.gen_name import GenerateCppName
from code_tools_grocsoftware.python_gen.gen_name import GeneratePythonName
from code_tools_grocsoftware.typescript_gen.gen_name import GenerateTypescriptName

class GenerateNames:
    """!
    @brief Class to generate names for files, imports and classes
    """

    def __init__(self, base_name:str, prog_lang:str):
        """!
        @brief Constructor
        @param base_name str - Base name to use for generation
        @param prog_lang str - Programming language
        """
        if prog_lang.lower() == "cpp":
            self.name_gen = GenerateCppName(base_name)
        elif prog_lang.lower() == "python":
            self.name_gen = GeneratePythonName(base_name)
        elif prog_lang.lower() == "typescript":
            self.name_gen = GenerateTypescriptName(base_name)
        else:
            raise ValueError("Unsupported programming language: "+prog_lang)

    def gen_class_name(self, lang_name:str = None)->str:
        """!
        @brief Generate class name
        @param lang_name str - Language name
        @return str - Class name
        """
        return self.name_gen.gen_class_name(lang_name)

    def gen_mock_class_name(self)->str:
        """!
        @brief Generate mock class name
        @return str - Mock class name
        """
        return self.name_gen.gen_mock_class_name()

    def gen_unittest_target_name(self, lang_name:str = None)->str:
        """!
        @brief Generate the unittest target class name based on the class and language names
        @return string - unittest target class name
        """
        return self.name_gen.gen_unittest_target_name(lang_name)

    def gen_import_list(self, lang_list:list, base_dir:str = "",
                        mock_inc:bool = False)->list:
        """!
        @brief Generate import name
        @param lang_list list - Language name list
        @param base_dir str - Base directory for import
        @param mock_inc bool - Include mock include file
        @return str - Import name
        """
        return self.name_gen.gen_import_list(lang_list, base_dir, mock_inc)

    def gen_inc_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate file name
        @param lang_name str - Language name
        @return str - File name
        """
        return self.name_gen.gen_inc_file_name(lang_name)

    def gen_src_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate file name
        @param lang_name str - Language name
        @return str - File name
        """
        return self.name_gen.gen_src_file_name(lang_name)

    def gen_test_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate test file name
        @param lang_name str - Language name
        @return str - Test file name
        """
        return self.name_gen.gen_test_file_name(lang_name)

    def gen_mock_inc_file_name(self)->str:
        """!
        @brief Generate test file name
        @return str - mock include file name
        """
        return self.name_gen.gen_mock_inc_file_name()

    def gen_mock_src_file_name(self)->str:
        """!
        @brief Generate test file name
        @return str - Test file name
        """
        return self.name_gen.gen_mock_src_file_name()
