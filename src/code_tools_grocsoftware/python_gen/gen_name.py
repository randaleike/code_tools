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

class GenerateName:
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

    def gen_import_name(self, base_dir:str, lang_name:str = None)->tuple[str,str]:
        """!
        @brief Generate import name
        @param base_dir str - Base directory for import
        @param lang_name str - Language name
        @return str - Import name
        """
        import_path = base_dir.replace("/",".")
        if import_path and not import_path.endswith("."):
            import_path += "."
        import_path += self._gen_base_file_name(lang_name)

        return import_path, self.gen_class_name(lang_name)

    def gen_file_name(self, lang_name:str = None)->str:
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
