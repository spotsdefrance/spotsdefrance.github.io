import OpenEXR,numpy as np,cv2,sys
def r(p):
    x=OpenEXR.File(p).channels();return x['RGBA'].pixels.astype('f4')
def ton(x):return np.clip((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0,1)**(1/2.2)
if __name__=='__main__':
    x=np.zeros((1080,1920,3),'f4')[::2,::2]+np.array([.02,.05,.12],'f4')
    for g in sys.argv[2:]:
        a=r(f'b/{g}.exr');x=x*(1-a[...,3:])+a[...,:3]
    cv2.imwrite(sys.argv[1],(ton(x)[...,::-1]*255).astype('u1'))
