import numpy as np
import matplotlib.pyplot as plot
from matplotlib.animation import FuncAnimation
from physics import *

#### Parameters
G  = 1
Ms = 1
m1 = 1e-3
m2 = 1e-4


dt = 0.01
orbits = 100


N= 1000
#R_ext = np.power(4,1/3)
#R_int = np.power(9,1/3)

rmin = 0.5
rmax = 2.5


#Initial conds

####------Planet------
r0 =np.array([[1,0]])#,[np.power(4,1/3),0]])
v0 =np.array([[0,1]])#,[0,np.sqrt(1/(r0[1][0]))]])

####-----ring------
r_ran= np.sqrt(np.random.uniform(rmin**2,rmax**2,N))
p_ran= np.random.uniform(0,2*np.pi,N)
#phis = np.linspace(0,2*np.pi,N,endpoint=False)

####----Inter-----
#rIpos, rIvel = condinit(R_int,phis)

####----Exter-----
#rEpos, rEvel = condinit(R_ext,phis)

rpos , rvel  = condinit(r_ran,p_ran)
####----Orbits-----
#r_1,r_part1,tau1= orbit(r0,v0,rIpos,rIvel,orbits)
#r1,r_part2,tau2 = orbit(r0,v0,rEpos,rEvel,orbits)
r , r_part, taus = orbit(r0,v0,rpos,rvel,orbits)
####----Animation----

fig, ax = plt.subplots()

# Plot inicial
#scat_int = ax.scatter(r_part1[0,:,0], r_part1[0,:,1], s=5)
#scat_ext = ax.scatter(r_part2[0,:,0], r_part2[0,:,1], s=5)
colores = r_ran
scat = ax.scatter(r_part[0,:,0],r_part[0,:,1], s=5,c=colores, cmap='viridis')
planet, = ax.plot([], [], 'go', ms=10)
ax.scatter(0, 0, color='r', s=100)
# Anillo inicial de referencia (fijo)
#ax.scatter(rEpos[:,0], rEpos[:,1], s=5, alpha=0.2, color='gray')
#ax.scatter(r_part2[-1,:,0], r_part2[-1,:,1], s=5,alpha=0.2, label='Ext_fin')
ax.scatter(rpos[:,0],rpos[:,1], s=2, alpha= 0.2, color='gray')
ax.set_xlim(-3, 3)
ax.set_ylim(-3, 3)
ax.set_aspect('equal')
ax.legend()
time_text = ax.text(0.05, 0.95, '', transform=ax.transAxes)
print(type(time_text))
def update(frame):
    #scat_int.set_offsets(r_part1[frame,:,:])
    #scat_ext.set_offsets(r_part2[frame,:,:])
    scat.set_offsets(r_part[frame,:,:])
    planet.set_data([r[frame,0]], [r[frame,1]])
    time_text.set_text(f't = {frame*dt/2/np.pi:.2f}')
    return scat, planet, time_text

ani = FuncAnimation(fig, update, frames=range(0, len(r), 10), 
                    interval=10, blit=True)
plt.show()
