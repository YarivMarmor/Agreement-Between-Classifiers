import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import tkinter as tk
import pytest
import numpy as np
from agreement_gui import App, parse_matrix, auto_scale, EXAMPLE
from agreement_calculator import calculate_metrics

def test_reference():
    m=parse_matrix(EXAMPLE,3,3)
    r=calculate_metrics(m,3,3)
    assert r["agreement"]==pytest.approx(.4825)
    assert r["repeatability"]==pytest.approx(.4925)
    assert r["inter_classifier_variation"]==pytest.approx(1/60)
    assert r["total_variation"]==pytest.approx(.5091666666666667)

@pytest.mark.parametrize("text",[".5 .5\n.2 .2","nan 0\n.5 .5","1.1 -.1\n.5 .5","1 0"])
def test_invalid(text):
    with pytest.raises(ValueError):parse_matrix(text,2,2)

def test_scale():
    assert auto_scale(300,200)==.75
    assert auto_scale(850,650)==1.
    assert auto_scale(4000,3000)==2.

def test_gui(monkeypatch,tmp_path):
    try:app=App()
    except tk.TclError:pytest.skip("No graphical display")
    try:
        app.update();app.geometry("500x350");app.update()
        app.calculate();app.update()
        assert app.result["agreement"]==pytest.approx(.4825)
        result=app.result
        app.display_size.set("200%");app.apply_scale();app.update()
        assert app.result is result
        assert app.viewport.xview()[1]<1 and app.viewport.yview()[1]<1
        app.fit_display();app.update()
        assert app.scale==.75
        assert app.result is result
        output=tmp_path/"result.csv"
        monkeypatch.setattr("agreement_gui.filedialog.asksaveasfilename",lambda **kw:str(output))
        app.export()
        assert "agreement" in output.read_text(encoding="utf-8-sig")
        app.k.set("4")
        assert app.result is None
        assert app.export_button.instate(["disabled"])
    finally:app.destroy()
