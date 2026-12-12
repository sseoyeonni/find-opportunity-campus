from copy import deepcopy


PRESETS = {
    "design": ["디자인/캐릭터/웹툰", "예체능/미술/음악"],
    "content": ["광고/마케팅", "영상/UCC/사진", "문학/글/시나리오"],
    "activity": [],
    "all": [],
}


def preset_conditions(building, conditions, available_categories):
    if not isinstance(building, str) or building not in PRESETS:
        raise ValueError("알 수 없는 캠퍼스 건물입니다.")
    result = deepcopy(conditions)
    result["categories"] = [field for field in PRESETS[building] if field in available_categories]
    if building == "activity":
        result["kinds"] = ["대외활동"]
    return result


def apply_campus_event(event, previous_token, conditions, available_categories):
    if not isinstance(event, dict):
        return conditions, previous_token, False
    building, token = event.get("building"), event.get("token")
    if not isinstance(building, str) or building not in PRESETS:
        return conditions, previous_token, False
    if not isinstance(token, str) or not token or len(token) > 100 or token == previous_token:
        return conditions, previous_token, False
    return preset_conditions(building, conditions, available_categories), token, True


def building_for_conditions(conditions, available_categories):
    selected = set(conditions.get("categories", []))
    if not selected:
        return "activity" if set(conditions.get("kinds", [])) == {"대외활동"} else "all"
    for building in ("design", "content"):
        fields = {field for field in PRESETS[building] if field in available_categories}
        if fields and selected == fields:
            return building
    return "custom"
