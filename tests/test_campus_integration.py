from pathlib import Path
import unittest
from unittest.mock import patch

from streamlit.testing.v1 import AppTest


BASE = Path(__file__).resolve().parents[1]


class CampusIntegrationTests(unittest.TestCase):
    def start(self):
        app = AppTest.from_file(str(BASE / "app.py"), default_timeout=45).run()
        self.assertEqual(len(app.exception), 0, [e.message for e in app.exception])
        return app

    def test_building_updates_real_filter_keeps_saves_and_other_conditions(self):
        app = self.start()
        next(b for b in app.button if b.label == "♡ 관심 저장").click().run()
        saved = list(app.session_state["saved_ids"])
        before = dict(app.session_state["search_conditions"])
        with patch("campus_component.campus_map", return_value={"building": "design", "token": "design-1"}):
            app.run()
        self.assertEqual(len(app.exception), 0, [e.message for e in app.exception])
        after = app.session_state["search_conditions"]
        self.assertEqual(after["categories"], ["디자인/캐릭터/웹툰", "예체능/미술/음악"])
        self.assertEqual(app.multiselect(key="condition_fields").value, after["categories"])
        for key in ("target", "kinds", "keywords", "min_days"):
            self.assertEqual(before[key], after[key])
        self.assertEqual(list(app.session_state["saved_ids"]), saved)
        with patch("campus_component.campus_map", return_value={"building": "activity", "token": "activity-2"}):
            app.run()
        self.assertEqual(len(app.exception), 0, [e.message for e in app.exception])
        self.assertEqual(app.multiselect(key="condition_kinds").value, ["대외활동"])
        self.assertEqual(app.multiselect(key="condition_fields").value, [])
        self.assertEqual(list(app.session_state["saved_ids"]), saved)
        self.assertGreater(len(app.get("download_button")), 1)

    def test_stale_event_does_not_overwrite_manual_selection(self):
        app = self.start()
        event = {"building": "content", "token": "old-event"}
        with patch("campus_component.campus_map", return_value=event):
            app.run()
            app.multiselect(key="condition_fields").set_value(["웹/모바일/IT"])
            next(b for b in app.button if b.label == "내 조건으로 추천받기").click().run()
        self.assertEqual(len(app.exception), 0, [e.message for e in app.exception])
        self.assertEqual(app.session_state["search_conditions"]["categories"], ["웹/모바일/IT"])

    def test_building_keeps_nondefault_sidebar_values_after_rerun(self):
        app = self.start()
        app.selectbox(key="condition_target").set_value("일반인")
        app.text_input(key="condition_keywords").set_value("패션")
        app.slider(key="condition_days").set_value(14)
        next(b for b in app.button if b.label == "내 조건으로 추천받기").click().run()
        with patch("campus_component.campus_map", return_value={"building": "design", "token": "nondefault"}):
            app.run()
        self.assertEqual(len(app.exception), 0, [e.message for e in app.exception])
        self.assertEqual(app.selectbox(key="condition_target").value, "일반인")
        self.assertEqual(app.text_input(key="condition_keywords").value, "패션")
        self.assertEqual(app.slider(key="condition_days").value, 14)
        next(b for b in app.button if b.label == "내 조건으로 추천받기").click().run()
        current = app.session_state["search_conditions"]
        self.assertEqual((current["target"], current["keyword_text"], current["min_days"]), ("일반인", "패션", 14))


if __name__ == "__main__":
    unittest.main()
