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

class GeneratePythonName:
    """!
    @brief Class to generate names for files, imports and classes
    """

    def __init__(self, base_name:str):
        """!
        @brief Constructor
        @param base_name str - Base name to use for generation
        """
        self.base_name = base_name
        self.base_file_name = re.sub(r'(?<!^)(?=[A-Z])', '_', base_name).lower()

    def _gen_base_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate file name
        @param lang_name str - Language name
        @return str - File name
        """
        if lang_name is None or lang_name == "":
            return self.base_file_name
        return self.base_file_name+"_"+lang_name.lower()

    def gen_class_name(self, lang_name:str = None)->str:
        """!
        @brief Generate class name
        @param lang_name str - Language name
        @return str - Class name
        """
        if lang_name is None or lang_name == "":
            return self.base_name
        return self.base_name+lang_name.capitalize()

    def gen_mock_class_name(self)->str:
        """!
        @brief Generate mock class name
        @return str - Mock class name
        """
        return "Mock"+self.base_name

    def gen_unittest_target_name(self, lang_name:str = None)->str:
        """!
        @brief Generate the unittest target class name based on the class and language names
        @return string - unittest target class name
        """
        if lang_name is not None:
            retstr = self.base_name+lang_name.capitalize()+"Test"
        else:
            retstr = self.base_name+"Test"
        return retstr

    def _gen_import_base_path(self, base_dir:str = "")->str:
        """!
        @brief Generate import base path
        @param lang_name str - Language name
        @param base_dir str - Base directory for import
        @return str - Import name
        """
        import_path = base_dir.replace("/",".")
        if import_path and not import_path.endswith("."):
            import_path += "."
        return import_path

    def _gen_import_name(self, base_dir:str = "", lang_name:str = None)->tuple:
        """!
        @brief Generate import name
        @param base_dir str - Base directory for import
        @param lang_name str - Language name
        @return tuple - Import class name:str, import location:str
        """
        import_path = self._gen_import_base_path(base_dir)
        import_path += self._gen_base_file_name(lang_name)

        return self.gen_class_name(lang_name), import_path

    def gen_import_list(self, lang_list:list, base_dir:str = "",
                        mock_inc:bool = False)->list:
        """!
        @brief Generate import name
        @param lang_list list - Language name list
        @param base_dir str - Base directory for import
        @param mock_inc bool - Include mock include file
        @return str - Import name
        """
        import_list = []
        if mock_inc:
            import_list.append((self.gen_mock_class_name(),
                                self._gen_import_base_path(base_dir)))

        for lang_name in lang_list:
            import_list.append(self._gen_import_name(base_dir, lang_name))

        return import_list

    def gen_inc_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate file name
        @param lang_name str - Language name
        @return str - File name
        """
        return self._gen_base_file_name(lang_name)

    def gen_src_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate file name
        @param lang_name str - Language name
        @return str - File name
        """
        return self._gen_base_file_name(lang_name)+".py"

    def gen_test_file_name(self, lang_name:str = None)->str:
        """!
        @brief Generate test file name
        @param lang_name str - Language name
        @return str - Test file name
        """
        return "test_"+self._gen_base_file_name(lang_name)+".py"

    def gen_mock_inc_file_name(self)->str:
        """!
        @brief Generate test file name
        @return str - mock include file name
        """
        return self._gen_base_file_name()

    def gen_mock_src_file_name(self)->str:
        """!
        @brief Generate test file name
        @return str - Test file name
        """
        return "mock_"+self._gen_base_file_name()+".py"
