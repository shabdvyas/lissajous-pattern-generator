"""Lissajous pattern generator."""
import math
def lissajous(a=3,b=2,delta=math.pi/2,w=61,h=21,steps=800):
    grid=[[" "]*w for _ in range(h)]
    for i in range(steps):
        t=2*math.pi*i/steps
        x=math.sin(a*t+delta); y=math.sin(b*t)
        cx=int((x+1)/2*(w-1)); cy=int((1-(y+1)/2)*(h-1)); grid[cy][cx]="*"
    return "\n".join("".join(r) for r in grid)
def demo():
    for a,b in ((3,2),(5,4)):
        print(f"Lissajous {a}:{b}"); print(lissajous(a,b))
if __name__=="__main__": demo()
