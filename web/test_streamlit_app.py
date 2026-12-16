"""Headless Streamlit integration checks (requires web/requirements.txt)."""
from pathlib import Path
import unittest
from streamlit.testing.v1 import AppTest

class StreamlitAppTests(unittest.TestCase):
    def test_example_edit_invalid_reset(self):
        app = AppTest.from_file(str(Path(__file__).with_name("streamlit_app.py"))).run()
        self.assertFalse(app.exception)
        app.button[0].click().run()
        self.assertFalse(app.exception)
        self.assertEqual({m.label:m.value for m in app.metric}, {
            "Agreement value": "0.482500",
            "Repeatability": "0.492500",
            "Inter-classifier variation": "0.016667",
            "Total variation": "0.509167",
        })
        app.text_area[0].set_value("1 0").run()
        self.assertEqual(len(app.metric), 0)
        app.button[0].click().run()
        self.assertTrue(app.error)
        app.button[1].click().run()
        app.button[0].click().run()
        self.assertEqual(len(app.metric), 4)
        app.button[2].click().run()
        self.assertEqual(app.text_area[0].value, "")
        self.assertEqual(len(app.metric), 0)
        self.assertFalse(app.exception)

if __name__ == "__main__":
    unittest.main()
