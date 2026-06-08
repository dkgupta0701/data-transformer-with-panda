import base64
import unittest

import app.transformer


class StructureTestSuite(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.MODULE = app.transformer
    
    def test_class_exists_transformer(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        
    def test_class_function_exists_transformer___init__(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_transformer___init__(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()
        )
        self.assertEqual(
            3,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should have 3 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`self`."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'aW5wdXRfcGF0aA==').decode(),
            args[1],
            msg=f"The argument #1 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`input_path`."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'b3V0cHV0X3BhdGg=').decode(),
            args[2],
            msg=f"The argument #2 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX19pbml0X18=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`output_path`."
        )
        
    def test_class_function_exists_transformer__generate_html(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_transformer__generate_html(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()
        )
        self.assertEqual(
            2,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should have 2 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`self`."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'cmVzdWx0cw==').decode(),
            args[1],
            msg=f"The argument #1 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX2dlbmVyYXRlX2h0bWw=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`results`."
        )
        
    def test_class_function_exists_transformer__parse_excel_file(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_transformer__parse_excel_file(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode()
        )
        self.assertEqual(
            1,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should have 1 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3BhcnNlX2V4Y2VsX2ZpbGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`self`."
        )
        
    def test_class_function_exists_transformer__process_input(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_transformer__process_input(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode()
        )
        self.assertEqual(
            1,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should have 1 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3Byb2Nlc3NfaW5wdXQ=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`self`."
        )
        
    def test_class_function_exists_transformer__save_output_file(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_transformer__save_output_file(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()
        )
        self.assertEqual(
            2,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should have 2 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`self`."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'dmFsdWU=').decode(),
            args[1],
            msg=f"The argument #1 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuX3NhdmVfb3V0cHV0X2ZpbGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`value`."
        )
        
    def test_class_function_exists_transformer_generate(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        
    def test_class_function_signature_match_transformer_generate(self):
        classes = _get_class_names(self.MODULE)
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            classes,
            msg=f"The class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"is not found, but it was marked as required."
        )
        functions = _get_class_function_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()
        )
        self.assertIn(
            base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode(),
            functions,
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()}` "
                f"is not found in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}`, "
                f"but it was marked as required."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()
        )
        self.assertEqual(
            2,
            len(args),
            msg=f"The function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should have 2 argument(s)."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'c2VsZg==').decode(),
            args[0],
            msg=f"The argument #0 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`self`."
        )
        args = _get_class_function_arg_names(
            self.MODULE,
            base64.b64decode(b'VHJhbnNmb3JtZXI=').decode(),
            base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()
        )
        self.assertEqual(
            base64.b64decode(b'b3V0cHV0X3R5cGU=').decode(),
            args[1],
            msg=f"The argument #1 of function "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXIuZ2VuZXJhdGU=').decode()}` "
                f"in class "
                f"`{base64.b64decode(b'VHJhbnNmb3JtZXI=').decode()}` "
                f"should be called "
                f"`output_type`."
        )
        

# === Internal functions, do not modify ===
import inspect

from types import ModuleType
from typing import List


def _get_function_names(module: ModuleType) -> List[str]:
    names = []
    functions = inspect.getmembers(module, lambda member: inspect.isfunction(member))
    for name, fn in functions:
        if fn.__module__ == module.__name__:
            names.append(name)
    return names


def _get_function_arg_names(module: ModuleType, fn_name: str) -> List[str]:
    arg_names = []
    functions = inspect.getmembers(module, lambda member: inspect.isfunction(member))
    for name, fn in functions:
        if fn.__module__ == module.__name__:
            if fn.__qualname__ == fn_name:
                args_spec = inspect.getfullargspec(fn)
                arg_names = args_spec.args
                if args_spec.varargs is not None:
                    arg_names.extend(args_spec.varargs)
                if args_spec.varkw is not None:
                    arg_names.extend(args_spec.varkw)
                arg_names.extend(args_spec.kwonlyargs)
                break
    return arg_names


def _get_class_names(module: ModuleType) -> List[str]:
    names = []
    classes = inspect.getmembers(module, lambda member: inspect.isclass(member))
    for name, cls in classes:
        if cls.__module__ == module.__name__:
            names.append(name)
    return names


def _get_class_function_names(module: ModuleType, cls_name: str) -> List[str]:
    fn_names = []
    classes = inspect.getmembers(module, lambda member: inspect.isclass(member))
    for cls_name_, cls in classes:
        if cls.__module__ == module.__name__:
            if cls_name_ == cls_name:
                functions = inspect.getmembers(
                    cls,
                    lambda member: inspect.ismethod(member)
                    or inspect.isfunction(member),
                )
                for fn_name, fn in functions:
                    fn_names.append(fn.__qualname__)
                break
    return fn_names


def _get_class_function_arg_names(
    module: ModuleType, cls_name: str, fn_name: str
) -> List[str]:
    arg_names = []
    classes = inspect.getmembers(module, lambda member: inspect.isclass(member))
    for cls_name_, cls in classes:
        if cls.__module__ == module.__name__:
            if cls_name_ == cls_name:
                functions = inspect.getmembers(
                    cls,
                    lambda member: inspect.ismethod(member)
                    or inspect.isfunction(member),
                )
                for fn_name_, fn in functions:
                    if fn.__qualname__ == fn_name:
                        args_spec = inspect.getfullargspec(fn)
                        arg_names = args_spec.args
                        if args_spec.varargs is not None:
                            arg_names.extend(args_spec.varargs)
                        if args_spec.varkw is not None:
                            arg_names.extend(args_spec.varkw)
                        arg_names.extend(args_spec.kwonlyargs)
                        break
                break
    return arg_names
