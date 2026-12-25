import numpy as np
def cent(nx,ny,a):
    "middle of the cell of each triangle, in the order of second_order.mesh"
    x,y=np.meshgrid((np.arange(nx)+.5)*a/nx,(np.arange(ny)+.5)/ny);return np.repeat(np.stack([x.ravel(),y.ravel()],1),2,axis=0)
