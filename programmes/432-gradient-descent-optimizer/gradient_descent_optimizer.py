"""Gradient descent with momentum and Adam for smooth objectives."""
import math
def gradient_descent(grad,x0,lr=0.1,steps=200,momentum=0.9,tol=1e-10):
    x=list(x0); v=[0.0]*len(x); history=[]
    for _ in range(steps):
        g=grad(x); history.append(list(x))
        if math.sqrt(sum(t*t for t in g))<tol: break
        v=[momentum*vi-lr*gi for vi,gi in zip(v,g)]
        x=[xi+vi for xi,vi in zip(x,v)]
    return x,history
def adam(grad,x0,lr=0.05,steps=500,beta1=0.9,beta2=0.999,eps=1e-8):
    x=list(x0); m=[0.0]*len(x); v=[0.0]*len(x); history=[]
    for t in range(1,steps+1):
        g=grad(x); history.append(list(x))
        m=[beta1*mi+(1-beta1)*gi for mi,gi in zip(m,g)]
        v=[beta2*vi+(1-beta2)*gi*gi for vi,gi in zip(v,g)]
        x=[xi-lr*(mi/(1-beta1**t))/(math.sqrt(vi/(1-beta2**t))+eps) for xi,mi,vi in zip(x,m,v)]
    return x,history
if __name__=="__main__":
    print(gradient_descent(lambda x:[2*x[0]], [5.0])[0], adam(lambda x:[2*(x[0]-3)],[0.0])[0])
