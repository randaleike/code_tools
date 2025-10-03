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

from code_tools_grocsoftware.base.param_return_tools import ParamRetDict
from code_tools_grocsoftware.base.doxygen_gen_tools import PyDoxyCommentGenerator
from code_tools_grocsoftware.base.json_language_list import LanguageDescriptionList

from code_tools_grocsoftware.python_gen.gen_lang_factory import LangSelectFunctionGenerator

class MockLanguageDescriptionList(LanguageDescriptionList):
    """!
    @brief Mock LanguageDescriptionList class for testing
    """
    def get_language_list(self)->list:
        """!
        @brief Get list of language names
        @return list - List of language names
        """
        return ["english", "french"]

    def get_language_data(self, lang_name:str)->tuple:
        """!
        @brief Get language data for a given language name
        @param lang_name str - Language name
        @return tuple - Language iso code, region data list
        """
        if "english" == lang_name:
            code = "en"
            regions = ["US", "UK"]
        elif "french" == lang_name:
            code = "fr"
            regions = ["FR", "CA"]
        else:
            code = "unknown"
        return code, regions

    def get_iso_code_data(self, lang_name:str)->str:
        """!
        @brief Get iso code for a given language name
        @param lang_name str - Language name
        @return str - Language iso code
        """
        if "english" == lang_name:
            return "en"
        if "french" == lang_name:
            return "fr"
        return "unknown"

    def get_default_data(self)->tuple:
        """!
        @brief Get default language data
        @return tuple - Default language data
        """
        return "english", "en"

def test001_gen_lang_factory():
    """!
    @brief Test LangSelectFunctionGenerator class
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    expected_param = ParamRetDict.build_param_dict("langid",
                                                   "string",
                                                   "Local language identification")


    assert lang_gen.base_class_name == "LanguageSelect"
    assert lang_gen.select_function_name == "get_local_language_select"
    assert lang_gen.base_intf_ret_ptr_type == "LanguageSelect"

    assert len(lang_gen.param_dict_list) == 1
    assert isinstance(lang_gen.param_dict_list, list)
    assert isinstance(lang_gen.param_dict_list[0], dict)
    assert lang_gen.param_dict_list[0] == expected_param

    expected_ret = ParamRetDict.build_return_dict(lang_gen.base_intf_ret_ptr_type,
                                                  "LanguageSelect<lang> object " \
                                                  "based on OS local language")
    assert isinstance(lang_gen.base_intf_ret_ptr_dict, dict)
    assert lang_gen.base_intf_ret_ptr_dict == expected_ret

    assert isinstance(lang_gen.lang_json_data, LanguageDescriptionList)
    assert isinstance(lang_gen.doxy_comment_gen, PyDoxyCommentGenerator)

def test002_gen_lang_factory_get_function_name():
    """!
    @brief Test LangSelectFunctionGenerator get_function_name method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    teststr = lang_gen.get_function_name()

    assert teststr == "get_local_language_select"

def test003_gen_lang_factory_gen_function_define():
    """!
    @brief Test LangSelectFunctionGenerator gen_function_define method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    testlist = lang_gen.gen_function_define()

    expectedstr = ["def get_local_language_select(langid:str) -> LanguageSelect:\n"]
    expectedstr.append('    """!\n')
    expectedstr.append("      @brief Determine the correct local language " \
                       "class from the input LANG environment setting\n")
    expectedstr.append("      \n")
    expectedstr.append('      @param langid {str} Local language identification\n')
    expectedstr.append("      \n")
    expectedstr.append("      @return LanguageSelect - LanguageSelect<lang> " \
                       "object based on OS local language\n")
    expectedstr.append('    """\n')

    assert len(testlist) == len(expectedstr)
    for index, cmpstr in enumerate(testlist):
        assert cmpstr == expectedstr[index]

def test004_gen_lang_factory_gen_function_end():
    """!
    @brief Test LangSelectFunctionGenerator gen_function_end method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    testlist = lang_gen.gen_function_end()
    assert testlist == "# end of function get_local_language_select\n"

def test005_gen_lang_factory_gen_function():
    """!
    @brief Test LangSelectFunctionGenerator gen_function method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", MockLanguageDescriptionList())

    testlist = lang_gen.gen_function()

    expectedlist = ['def get_local_language_select(langid:str) -> LanguageSelect:\n',
                    '    """!\n',
                    '      @brief Determine the correct local language class from the input LANG environment setting\n',
                    '      \n',
                    '      @param langid {str} Local language identification\n',
                    '      \n',
                    '      @return LanguageSelect - LanguageSelect<lang> object based on OS local language\n',
                    '    """\n',
                    "    # Break the string into its components\n",
                    "    lang = langid[0][:2]\n\n",
                    "    # Determine the language\n",
                    '    if lang == "en":\n',
                    "        return LanguageSelectEnglish()\n",
                    '    elif lang == "fr":\n',
                    "        return LanguageSelectFrench()\n",
                    "    else:\n",
                    "        # unknown language code, use default language\n",
                    "        return LanguageSelectEnglish()\n",
                    "# end of function get_local_language_select\n"]

    assert len(testlist) == len(expectedlist)
    for index, cmpstr in enumerate(testlist):
        assert cmpstr == expectedlist[index]

def test006_gen_lang_factory_gen_return_function_call():
    """!
    @brief Test LangSelectFunctionGenerator _gen_make_return_statement method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    testlist = lang_gen.gen_return_function_call()
    expectedlist = ["    # Get the local code\n",
                    "    langid = locale.getdefaultlocale()\n\n",
                    "    return "+lang_gen.select_function_name+"(langid)\n"]

    assert len(testlist) == len(expectedlist)
    for index, cmpstr in enumerate(testlist):
        assert cmpstr == expectedlist[index]

# pylint: disable=protected-access

def test007_gen_unittest_def():
    """!
    @brief Test LangSelectFunctionGenerator gen_unittest_def method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    testlist = lang_gen._gen_unittest_def("test_get_local_language_select",
                                          "Test description")

    expectedlist = ['def test_get_local_language_select():\n',
                    '    """!\n',
                    '      @brief Test description\n',
                    '      \n',
                    '    """\n']

    assert len(testlist) == len(expectedlist)
    for index, cmpstr in enumerate(testlist):
        assert cmpstr == expectedlist[index]

def test008_gen_unittest_test():
    """!
    @brief Test LangSelectFunctionGenerator _gen_unittest_test method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())
    testlist = lang_gen._gen_unittest_test("test_get_local_language_select_en_us",
                                           "en_US.UTF-8",
                                           'en',
                                           'get_iso_code',
                                           "LanguageSelectEnglish")
    expectedlist = ['def test_get_local_language_select_en_us():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select en_US.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("en_US.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectEnglish)\n',
                    '    assert "en" == test_var.get_iso_code()\n'
                    ]

    assert len(testlist) == len(expectedlist)
    for index, cmpstr in enumerate(testlist):
        assert cmpstr == expectedlist[index]

def test009_gen_import_definition():
    """!
    @brief Test LangSelectFunctionGenerator gen_import_definition method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    testlist = lang_gen.gen_import_definition("code_tools_grocsoftware.languages.language_select",)

    expectedstr = "from code_tools_grocsoftware.languages.language_select import get_local_language_select\n"
    assert testlist == expectedstr

def test010_gen_unit_test():
    """!
    @brief Test LangSelectFunctionGenerator gen_unit_test method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", MockLanguageDescriptionList())

    testlist = lang_gen.gen_unit_test('get_iso_code', 'languages')

    expectedlist = ["from languages.language_select_english import LanguageSelectEnglish\n",
                    "from languages.language_select_french import LanguageSelectFrench\n",
                    "from languages.language_select import get_local_language_select\n",
                    '\n',
                    'def test_english_US_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select en_US.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("en_US.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectEnglish)\n',
                    '    assert "en" == test_var.get_iso_code()\n',
                    '\n',
                    'def test_english_UK_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select en_UK.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("en_UK.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectEnglish)\n',
                    '    assert "en" == test_var.get_iso_code()\n',
                    '\n',
                    'def test_english_unknown_region_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select en_XX.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("en_XX.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectEnglish)\n',
                    '    assert "en" == test_var.get_iso_code()\n',
                    '\n',
                    'def test_french_FR_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select fr_FR.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("fr_FR.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectFrench)\n',
                    '    assert "fr" == test_var.get_iso_code()\n',
                    '\n',
                    'def test_french_CA_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select fr_CA.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("fr_CA.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectFrench)\n',
                    '    assert "fr" == test_var.get_iso_code()\n',
                    '\n',
                    'def test_french_unknown_region_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select fr_XX.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("fr_XX.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectFrench)\n',
                    '    assert "fr" == test_var.get_iso_code()\n',
                    '\n',
                    'def test_unknown_language_selection():\n',
                    '    """!\n',
                    '      @brief Test get_local_language_select xx_XX.UTF-8 selection case\n',
                    '      \n',
                    '    """\n',
                    '    # Generate the test language string object\n',
                    '    test_var = get_local_language_select("xx_XX.UTF-8")\n',
                    '    assert isinstance(test_var, LanguageSelectEnglish)\n',
                    '    assert "en" == test_var.get_iso_code()\n',
                    ]

    assert len(testlist) == len(expectedlist)
    for index, cmpstr in enumerate(testlist):
        assert cmpstr == expectedlist[index]

def test011_gen_unittest_function_call():
    """!
    @brief Test LangSelectFunctionGenerator gen_unittest_function_call method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    test_body = lang_gen.gen_unittest_function_call("test")

    expected = ["    langid = local.getdefaultlocale()\n",
                "    test = get_local_language_select(langid)\n"
               ]

    assert len(test_body) == len(expected)
    for index, cmpstr in enumerate(test_body):
        assert cmpstr == expected[index]

def test012_get_unittest_file_name():
    """!
    @brief Test LangSelectFunctionGenerator get_unittest_file_name method
    """
    # Create a LangSelectFunctionGenerator object
    lang_gen = LangSelectFunctionGenerator("LanguageSelect", LanguageDescriptionList())

    teststr = lang_gen.get_unittest_file_name()
    assert teststr == "test_get_local_language_select.py"