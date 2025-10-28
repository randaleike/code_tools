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
from code_tools_grocsoftware.base.project_json import ProjectDescription

from code_tools_grocsoftware.base.json_language_list import LanguageDescriptionList
from code_tools_grocsoftware.base.json_string_class_description import StringClassDescription
from code_tools_grocsoftware.base.translate_text_parser import TransTxtParser

from code_tools_grocsoftware.python_gen.gen_name import GeneratePythonName as GenerateName
from code_tools_grocsoftware.python_gen.gen_lang_factory import LangSelectFunctionGenerator
from code_tools_grocsoftware.python_gen.string_class_tools import BasePythonStringClassGenerator

# Add additional OS lang select classes here

class GenerateLangFiles(BasePythonStringClassGenerator):
    """!
    Class takes the LanguageDescriptionList JSON data and StringClassDescription JSON
    data and generates the base and language specific source, include, mock and unittest
    files.
    """
    def __init__(self, project_data:ProjectDescription):
        """!
        @brief GenerateBaseLangFile constructor

        @param project_data {ProjectDescription} JSON project data object
        """
        ## Json project data object
        self.project_data = project_data
        ## Json language data list object
        self.json_lang_data:LanguageDescriptionList = project_data.get_lang_data()
        ## Json string class description object
        self.json_str_data:StringClassDescription = project_data.get_string_data()

        super().__init__(self.json_str_data.get_base_class_name(),
                         self.project_data.get_version())

        ## Master language selection function name
        self.master_function_name = self.json_str_data.get_base_selection_name()

        ## Name space name
        self.namespace_name = self.json_str_data.get_namespace_name()

        ## Name generator object
        self.name_gen = GenerateName(self.base_class_name)

        ## Master language selection function generator
        self.master_func_gen = LangSelectFunctionGenerator(self.json_str_data.get_base_class_name(),
                                                           self.json_lang_data)

        ## Parameter test value dictionary
        #  {param_name: (value, is_text)}
        #  is_text is True if the value is a text string and should be quoted
        #  when used in the test code
        self.test_param_values = self.json_str_data.get_test_param_values()

    def _get_param_test_value(self, param_name:str)->str:
        """!
        @brief Return the parameter test value
        @param param_name (string) Name fot the value
        @return string - Test value
        """
        if param_name in self.test_param_values:
            value, is_text = self.test_param_values[param_name]
            if is_text:
                retstr = "\""+value+"\""
            else:
                retstr = value
        else:
            retstr = "42"
        return retstr

    def _gen_property_code(self, lang_name:str, property_name:str, property_return:dict)->list:
        """!
        @brief Generate property function code
        @param lang_name {string} Language name
        @param property_name {string} Language property name
        @param property_return {dictionary} Property method return dictionary
        @return list of strings - Inline code
        """
        is_text = LanguageDescriptionList.is_property_text(property_name)
        code_text = []

        if ParamRetDict.is_return_list(property_return):
            # List case
            code_text.append("returnData = []")
            data_list = self.json_lang_data.get_property_data(lang_name, property_name)

            # Determine data type
            for data_item in data_list:
                code_text.append(self.gen_add_list_statment("returnData", str(data_item), is_text))
            code_text.append("return returnData;")
        else:
            # Single item case
            data_item = self.json_lang_data.get_property_data(lang_name, property_name)
            code_text.append(self.gen_return_statment(str(data_item), is_text))

        return code_text

    def _write_src_property_methods(self, file, lang_name:str):
        """!
        @brief Write the property method sourc file definitios

        @param file {File} File to write the data to
        @param lang_name {string} Language name or None this is for the base file
        """
        if lang_name is not None:
            method_list = self.json_str_data.get_property_method_list()
            for method in method_list:
                name, desc, params, ret = self.json_str_data.get_property_method_data(method)

                # Get the language data replacements
                code_text = self._gen_property_code(lang_name, name, ret)

                # Output final declaration
                method_def = self.write_method(method, desc, params, ret,
                                               None, False, code_text)
                file.writelines(method_def)

    def _write_src_translate_methods(self, file, lang_name:str = None):
        """!
        @brief Write the property method definitions

        @param file {File} File to write the data to
        @param lang_name {string} Language name or None this is for the base file
        """

        methods = self.json_str_data.get_tranlate_method_list()
        for name in methods:
            # Get the language generation string if needed
            target_lang = self.json_lang_data.get_iso_code_data(lang_name)

            # Get the language data replacements
            stream_data = self.json_str_data.get_tranlate_method_text_data(name, target_lang)
            code_text = self.gen_stream_code(stream_data)

            desc, params, ret = self.json_str_data.get_tranlate_method_function_data(name)

            # Output final declaration
            method_def = self.write_method(name, desc, params, ret,
                                            None, False, [code_text])
            file.writelines(method_def)

    def write_base_src_file(self, srcfile):
        """!
        @brief Write the language specific source file

        @param srcfile {File} File to write the data to
        """
        # Set the class name and description
        group_name = self.project_data.get_group_name()
        group_desc = self.project_data.get_group_desc()

        # Write the common header
        srcfile.writelines(self._generate_file_header(self.project_data.get_eula(),
                                                      self.project_data.get_owner(),
                                                      self.project_data.get_creation_year()))
        srcfile.writelines(["\n"]) # whitespace for readability

        # Write the import block
        import_list = self.gen_import_block([("re", None)])
        srcfile.writelines(import_list)
        srcfile.writelines(["\n"]) # whitespace for readability

        # Write the group block
        if group_name is not None:
            filename = self.name_gen.gen_file_name()
            srcfile.writelines(self.doxy_comment_gen.gen_doxy_defgroup(filename,
                                                                       group_name,
                                                                       group_desc))
            srcfile.writelines(["\n"]) # whitespace for readability

        # Add the master generation function code
        srcfile.writelines(self.master_func_gen.gen_function())
        srcfile.writelines(["\n"]) # whitespace for readability

        if group_name is not None:
            # Complete the doxygen group
            srcfile.writelines(self.doxy_comment_gen.gen_doxy_group_end())

    def write_lang_src_file(self, srcfile, lang_name:str, importbase:str="."):
        """!
        @brief Write the language specific source file

        @param srcfile {File} File to write the data to
        @param lang_name {string} - Language name
        @param importbase {string} - Base path for imports
        """
        # Set the class name and description
        group_name = self.project_data.get_group_name()
        group_desc = self.project_data.get_group_desc()

        # Write the common header
        srcfile.writelines(self._generate_file_header(self.project_data.get_eula(),
                                                      self.project_data.get_owner(),
                                                      self.project_data.get_creation_year()))
        srcfile.writelines(["\n"]) # whitespace for readability

        # Write the include block
        include_list = [self.master_func_gen.gen_import_entry(importbase)]
        srcfile.writelines(self.gen_import_block(include_list))
        srcfile.writelines(["\n"]) # whitespace for readability

        if group_name is not None:
            filename = self.name_gen.gen_file_name(lang_name)
            srcfile.writelines(self.doxy_comment_gen.gen_doxy_defgroup(filename,
                                                                       group_name,
                                                                       group_desc))
            srcfile.writelines(["\n"]) # whitespace for readability

        # Add the property fetch methods
        self._write_src_property_methods(srcfile, lang_name)
        srcfile.writelines(["\n"]) # whitespace for readability

        # Add the string generation methods
        self._write_src_translate_methods(srcfile, lang_name)
        srcfile.writelines(["\n"]) # whitespace for readability

        if group_name is not None:
            # Complete the doxygen group
            srcfile.writelines(self.doxy_comment_gen.gen_doxy_group_end())

    def write_base_unittest_file(self, utfile, importbase:str):
        """!
        @brief Write the OS language selection CPP file
        @param utfile {File} File to write the data to
        @param importbase {string} - Base path for imports
        """
        # Set the class name and description
        group_name = self.project_data.get_group_name()
        group_desc = self.project_data.get_group_desc()
        get_iso_name = self.json_str_data.get_iso_property_method_name()

        # Write the common header data
        utfile.writelines(self._generate_file_header(self.project_data.get_eula(),
                                                     self.project_data.get_owner(),
                                                     self.project_data.get_creation_year()))
        utfile.writelines(["\n"]) # whitespace for readability

        # Add doxygen group start
        if group_name is not None:
            fname = self.master_func_gen.get_unittest_file_name()
            utfile.writelines(self.doxy_comment_gen.gen_doxy_defgroup(fname,
                                                                      group_name+'unittest',
                                                                      group_desc+'unit test'))
            utfile.writelines(["\n"]) # whitespace for readability

        # Add the common includes
        import_list = [self.master_func_gen.gen_import_entry(importbase)]
        utfile.writelines(self.gen_import_block(import_list))
        utfile.writelines(["\n"]) # whitespace for readability

        # Add the master selection function
        utfile.writelines(["\n"]) # whitespace for readability
        utfile.writelines(self.master_func_gen.gen_unit_test(get_iso_name, importbase))

        # Complete the doxygen group
        if group_name is not None:
            utfile.writelines(["\n"]) # whitespace for readability
            utfile.writelines(self.doxy_comment_gen.gen_doxy_group_end())

    def _generate_property_unittest(self, method:str, langname:str)->list:
        """!
        @brief Generate the unit test for the input property method
        @param propertyMethod {string} Property function name
        @param langname {string} Language name
        @return list of strings - Test code to output
        """
        pname, _, pparams, pret = self.json_str_data.get_property_method_data(method)
        ut_section = self.json_str_data.get_language_class_name(langname)

        param_data = []
        for param in pparams:
            param_data.append(self._get_param_test_value(ParamRetDict.get_param_name(param)))

        # Build the test assertion expected data
        is_list = ParamRetDict.is_mod_list(ParamRetDict.get_return_type_mod(pret))
        if is_list:
            expected = []
            for item in self.json_lang_data.get_property_data(langname, pname):
                expected.append(item)
        else:
            expected = [self.json_lang_data.get_property_data(langname, pname)]

        return self.generate_property_unittest(method, ut_section, pret,
                                               expected, param_data,
                                               LanguageDescriptionList.is_property_text(pname))

    def _generate_translate_unittest(self, method:str, langname:str)->list:
        """!
        @brief Generate the unit test for the input property method
        @param method {string} Property function name
        @param langname {string} Language name
        @return list of strings - Test code to output
        """
        ut_section = self.json_str_data.get_language_class_name(langname)
        _, tparams, _ = self.json_str_data.get_tranlate_method_function_data(method)
        param_data = []
        for param in tparams:
            param_data.append(self._get_param_test_value(ParamRetDict.get_param_name(param)))

        # Build the expected string
        target_lang = self.json_lang_data.get_iso_code_data(langname)
        str_data = self.json_str_data.get_tranlate_method_text_data(method, target_lang)
        expected = TransTxtParser.assemble_test_return_string(str_data,
                                                              self.test_param_values)

        return self.generate_translate_unittest(method, ut_section,
                                                expected, param_data)

    def write_lang_unittest_file(self, utfile, lang:str, importbase:str="."):
        """!
        @brief Write the OS specific language selection CPP file
        @param utfile {File} File to write the data to
        @param lang {string} Language name
        @param importbase {string} - Base path for imports
        """
        # Set the class name and description
        group_name = self.project_data.get_group_name()
        group_desc = self.project_data.get_group_desc()
        fname = self.name_gen.gen_test_file_name(lang)

        # Write the common header data
        utfile.writelines(self._generate_file_header(self.project_data.get_eula(),
                                                     self.project_data.get_owner(),
                                                     self.project_data.get_creation_year()))
        utfile.writelines(["\n"]) # whitespace for readability

        # Add the common includes
        include_list = [self.master_func_gen.gen_import_entry(importbase)]
        utfile.writelines(self.gen_import_block(include_list))
        utfile.writelines(["\n"]) # whitespace for readability

        # Add doxygen group start
        if group_name is not None:
            utfile.writelines(self.doxy_comment_gen.gen_doxy_defgroup(fname,
                                                                      group_name+'unittest',
                                                                      group_desc+'unit test'))

            utfile.writelines(["\n"]) # whitespace for readability

        # Add using namespace
        utfile.writelines(self.gen_using_namespace(self.namespace_name))

        # Add the property unittest methods
        method_list = self.json_str_data.get_property_method_list()
        for method_name in method_list:
            utfile.writelines(self._generate_property_unittest(method_name, lang))
            utfile.writelines(["\n"]) # whitespace for readability

        # Add the string generation methods
        method_list = self.json_str_data.get_tranlate_method_list()
        for method_name in method_list:
            utfile.writelines(self._generate_translate_unittest(method_name, lang))
            utfile.writelines(["\n"]) # whitespace for readability

        # Complete the doxygen group
        if group_name is not None:
            utfile.writelines(["\n"]) # whitespace for readability
            utfile.writelines(self.doxy_comment_gen.gen_doxy_group_end())
