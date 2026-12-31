"""Average the hidden pinching tester over all six unbiased bases in dimension five."""
from cmath import exp,pi
d,r=5,4
states=[[int(i==j) for j in range(d)] for i in range(d)]
states += [[exp(2j*pi*(a*j*j+b*j)/d)/d**.5 for j in range(d)]
           for a in range(d) for b in range(d)]
for mask in range(4):
    total=0
    for psi in states:
        for start in range(d):
            masses={}
            for i in range(r):
                z=i&mask
                masses[z]=masses.get(z,0)+abs(psi[(start+i)%d])**2
            total+=sum(v*v for v in masses.values())/r
    advantage=total/len(states)-1/d
    width=r//(2**mask.bit_count())
    assert abs(advantage-(d*width-1)/(d*(d+1)))<1e-12
    print(mask,round(advantage,9))
