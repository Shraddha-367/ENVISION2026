"""Smoke test the deployable Streamlit entry point using bundled recorded data."""
from pathlib import Path
from streamlit.testing.v1 import AppTest

ROOT = Path(__file__).resolve().parents[1]

def test_explorer():
    app = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=120).run()
    assert not app.exception
    assert not app.error
    assert app.metric[0].value == "2,123"
    assert app.metric[1].value == "434"
    assert {t.label for t in app.tabs} == {"Anomaly overview", "Signal explorer"}
    assert len(app.get("plotly_chart")) >= 5
    channels = app.multiselect(key="channels")
    channels.select(channels.options[0]).run()
    assert not app.exception
    assert not app.error
    assert 0 < int(app.metric[0].value.replace(",", "")) < 2123

if __name__ == "__main__":
    test_explorer()
    print("Dashboard smoke test passed.")
