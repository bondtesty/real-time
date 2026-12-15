import base64, unittest
from demo.vision import observe, validate

def event():
    return {"seq":1,"source":"screen","prompt":"describe","image":"data:image/jpeg;base64,"+base64.b64encode(b"\xff\xd8mock").decode()}

class VisionTests(unittest.TestCase):
    def test_mock(self):
        result=observe(event())
        self.assertEqual(result["seq"],1)
        self.assertEqual(result["backend"],"mock")
        self.assertIn("no visual understanding",result["text"])
    def test_sources(self):
        for source in ("image","screen","camera","video"):
            self.assertEqual(validate(dict(event(),source=source))["source"],source)
    def test_bad_image(self):
        for image in ("https://example.com/x","data:image/jpeg;base64,?","data:image/jpeg;base64,YQ=="):
            with self.assertRaises(ValueError):validate(dict(event(),image=image))
    def test_bad_source(self):
        with self.assertRaises(ValueError):validate(dict(event(),source="other"))
    def test_bad_prompt(self):
        with self.assertRaises(ValueError):validate(dict(event(),prompt=""))
