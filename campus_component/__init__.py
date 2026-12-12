from pathlib import Path

import streamlit.components.v1 as components


_campus = components.declare_component(
    "opportunity_campus", path=str(Path(__file__).parent / "frontend")
)


def campus_map(selected="all", fields=None, kinds=None, ack=None, key="campus_map"):
    return _campus(
        selected=selected, fields=fields or [], kinds=kinds or [], ack=ack, key=key, default=None
    )
