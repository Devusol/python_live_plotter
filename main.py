import data_sim as ds
from plotter import *

plotter_class = Plotter()


idx=0
while True:
    y = ds.sin(idx)
    entry = (idx, y)

    idx+=0.01
    print(entry)
