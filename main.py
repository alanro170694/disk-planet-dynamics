import numpy as np
import matplotlib.pyplot as plot
from matplotlib.animation import FuncAnimation
from physics import *

#### Parameters
G  = 1
Ms = 1
m1 = 1e-3
m2 = 1e-8


dt = 0.01
orbits = 500



#R_ext = np.power(4,1/3)
#R_int = np.power(9,1/3)

rmin = 0.5
rmax = 2.5


#Initial conds

####------Planet------
r0 =np.array([[1,0]])#,[np.power(4,1/3),0]])
v0 =np.array([[0,1]])#,[0,np.sqrt(1/(r0[1][0]))]])

####-----ring------
N_rings = 10
N_per_ring = 30
r_ran= np.linspace(0.5, 2.5, N_rings)# np.sqrt(np.random.uniform(rmin**2,rmax**2,N))
#p_ran= #np.random.uniform(0,2*np.pi,N)
phis = np.linspace(0,2*np.pi,N_per_ring,endpoint=False)
R, PHI = np.meshgrid(r_ran,phis)
R = R.flatten()
PHI = PHI.flatten()

N = N_rings * N_per_ring
####----Inter-----
#rIpos, rIvel = condinit(R_int,phis)

####----Exter-----
#rEpos, rEvel = condinit(R_ext,phis)

rpos , rvel  = condinit(R,PHI)
####----Orbits-----
#r_1,r_part1,tau1= orbit(r0,v0,rIpos,rIvel,orbits)
#r1,r_part2,tau2 = orbit(r0,v0,rEpos,rEvel,orbits)
r , r_part, taus = orbit(r0,v0,rpos,rvel,orbits,Feeldisk=True)
####----Animation----

fig, ax = plt.subplots()

# Plot inicial
#scat_int = ax.scatter(r_part1[0,:,0], r_part1[0,:,1], s=5)
#scat_ext = ax.scatter(r_part2[0,:,0], r_part2[0,:,1], s=5)
colores = R 
scat = ax.scatter(r_part[0,:,0],r_part[0,:,1], s=5,c=colores, cmap='viridis')
planet, = ax.plot([], [], 'go', ms=10)
ax.scatter(0, 0, color='r', s=100)
ax.scatter(r0[0][0],r0[0][1], color='g', alpha=0.2, s=50)
# Anillo inicial de referencia (fijo)
#ax.scatter(rEpos[:,0], rEpos[:,1], s=5, alpha=0.2, color='gray')
#ax.scatter(r_part2[-1,:,0], r_part2[-1,:,1], s=5,alpha=0.2, label='Ext_fin')
ax.scatter(rpos[:,0],rpos[:,1], s=2, alpha= 0.2, color='gray')
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.legend()
time_text = ax.text(0.05, 0.95, '', transform=ax.transAxes)
def update(frame):
    #scat_int.set_offsets(r_part1[frame,:,:])
    #scat_ext.set_offsets(r_part2[frame,:,:])
    scat.set_offsets(r_part[frame,:,:])
    planet.set_data([r[frame,0]], [r[frame,1]])
    time_text.set_text(f't = {frame*dt/2/np.pi:.2f}')
    return scat, planet, time_text

ani = FuncAnimation(fig, update, frames=range(0, len(r), 10), 
                    interval=10, blit=True)

#r_mag = np.sqrt(r[:,0]**2 + r[:,1]**2)
#plt.plot(r_mag)
#plt.xlabel('paso')
#plt.ylabel('r planeta')
plt.show()
