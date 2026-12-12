from pathlib import Path
from tempfile import TemporaryDirectory

import streamlit.components.v1 as components

from campus_ui import CAMPUS_HTML


_runtime_files = TemporaryDirectory(prefix="opportunity-campus-")
_runtime_path = Path(_runtime_files.name)
(_runtime_path / "index.html").write_text(CAMPUS_HTML, encoding="utf-8")


def component_directory():
    """Streamlit에 제공할 임시 화면 폴더입니다. 제출 소스는 .py만 사용합니다."""
    return _runtime_path


_campus = components.declare_component(
    "opportunity_campus", path=str(component_directory())
)


def campus_map(selected="all", fields=None, kinds=None, ack=None, key="campus_map"):
    return _campus(
        selected=selected, fields=fields or [], kinds=kinds or [], ack=ack, key=key, default=None
    )
