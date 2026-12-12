import unittest

from campus_state import apply_campus_event, building_for_conditions, preset_conditions


FIELDS = ["디자인/캐릭터/웹툰", "예체능/미술/음악", "광고/마케팅", "영상/UCC/사진", "문학/글/시나리오", "웹/모바일/IT"]
BASE = dict(target="청소년", kinds=["공모전", "대외활동"], categories=["웹/모바일/IT"], keyword_text="SNS, 패션", keywords=["sns", "패션"], min_days=14)


class CampusStateTests(unittest.TestCase):
    def test_design_changes_only_categories(self):
        result = preset_conditions("design", BASE, FIELDS)
        self.assertEqual(result["categories"], FIELDS[:2])
        for key in ("target", "kinds", "keyword_text", "keywords", "min_days"):
            self.assertEqual(result[key], BASE[key])
        self.assertEqual(BASE["categories"], ["웹/모바일/IT"])

    def test_activity_sets_type_but_keeps_other_conditions(self):
        result = preset_conditions("activity", BASE, FIELDS)
        self.assertEqual(result["kinds"], ["대외활동"])
        self.assertEqual(result["categories"], [])
        self.assertEqual(result["min_days"], 14)
        self.assertEqual(result["keyword_text"], "SNS, 패션")

    def test_all_clears_fields_without_resetting_other_filters(self):
        result = preset_conditions("all", BASE, FIELDS)
        self.assertEqual(result["categories"], [])
        self.assertEqual(result["kinds"], BASE["kinds"])

    def test_missing_categories_are_not_invented(self):
        result = preset_conditions("content", BASE, ["광고/마케팅"])
        self.assertEqual(result["categories"], ["광고/마케팅"])

    def test_event_is_applied_once(self):
        result, token, changed = apply_campus_event({"building": "design", "token": "click-1"}, None, BASE, FIELDS)
        self.assertTrue(changed)
        again, _, changed = apply_campus_event({"building": "design", "token": "click-1"}, token, BASE, FIELDS)
        self.assertFalse(changed)
        self.assertEqual(again, BASE)
        self.assertEqual(building_for_conditions(result, FIELDS), "design")

    def test_invalid_events_never_change_filters(self):
        for event in (None, {}, {"building": "other", "token": "x"}, {"building": "design", "token": 1}, {"building": ["design"], "token": "x"}):
            result, token, changed = apply_campus_event(event, "previous", BASE, FIELDS)
            self.assertFalse(changed)
            self.assertEqual(result, BASE)
            self.assertEqual(token, "previous")

    def test_manual_custom_fields_remain_distinct(self):
        self.assertEqual(building_for_conditions(BASE, FIELDS), "custom")
        self.assertEqual(building_for_conditions(preset_conditions("content", BASE, FIELDS), FIELDS), "content")


if __name__ == "__main__":
    unittest.main()
