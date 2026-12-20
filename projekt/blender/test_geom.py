import pytest
from geom import POKOJE, pole
from siatka import M

@pytest.mark.parametrize("pokoj,oczekiwane",[("przedpokoj",8.72),("salon",17.65),("sypialnia",11.87),("biuro",8.10),("lazienka",5.40)])
def test_metraz(pokoj,oczekiwane):
    assert abs(pole(pokoj)-oczekiwane)<0.015

def test_cyl_zamkniety():
    m=M(); m.cyl(0,0,0.5,0,1,n=12)
    g=m.geometry()
    assert len(g["vertices"])==24 and len(g["faces"])==14

def test_box_geometria():
    m=M(); m.box(0,1,0,1,0,1)
    g=m.geometry()
    assert len(g["vertices"])==8 and len(g["faces"])==6
