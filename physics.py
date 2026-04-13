import numpy as np
import matplotlib.pyplot as plt


#rn+1 = rn +vn*dt
#vn+1 = vn + an*dt
orbits = 500

#rn+1 = rn +vn*dt
#vn+1 = vn + an*dt

#Constants
G = 1
Ms= 1
m1= 1e-3
m2= 1e-8


N = 300
dt= 0.01


def a_1d(r1):
    # versión original para el planeta
    return -(G*Ms/np.power(r1[0]**2+r1[1]**2, 3/2)*r1)

def a_nd(r1, r2, m):
    # versión vectorizada para las partículas
    eps = 0.05
    delta = r2 - r1
    dist3 = np.power(delta[:,0]**2 + delta[:,1]**2 + eps**2, 3/2)
    dist_star = np.power(r1[:,0]**2 + r1[:,1]**2, 3/2)
    a_star = -G*Ms/dist_star[:,np.newaxis]*r1
    a_plan = G*m/dist3[:,np.newaxis]*delta
    return a_star + a_plan

def torque(r1, r2, m):
        delta = r2-r1
        dist3 = np.power(delta[:,0]**2 + delta[:,1]**2,3/2)
        F = G*m/dist3[:,np.newaxis]*delta  #fuerza de cada part (N,2)
        F_total = np.sum(F,axis = 0) #fuerza tota (2,)
        return r1[0]*F_total[1] - r1[1]*F_total[0] # tao = x*fy - y*fx


def orbit(r0,v0,ring0,ring0v,num,Feeldisk=False):
    T=np.arange(0,2*np.pi*num,dt)
    r_1=np.zeros((len(T),2))
    v_1=np.zeros((len(T),2))
    an_1=np.zeros((len(T),2))
    r_part = np.zeros((len(T),N,2))
    v_part = np.zeros((len(T),N,2))
    a_part = np.zeros((len(T),N,2))
    tau = np.zeros(len(T))
    r1_0=np.array(r0[0])

    def a_total(r1,r2):
        a_est = a_1d(r1)
        if Feeldisk:
           eps = 0.05
           delta = r2-r1
           dist3 = np.power(delta[:,0]**2 +delta[:,1]**2 + eps**2, 3/2)
           a_disc = np.sum(G*m2/dist3[:,np.newaxis]*delta, axis=0)/m1
           return a_est + a_disc
        return a_est

    #r2_0=np.array(r0[1])
    v1_0=np.array(v0[0])+a_total(r1_0,ring0)*0.5*dt
    r_1[0],v_1[0],an_1[0]=r1_0,v1_0,a_total(r1_0,ring0)
    #r_2[0],v_2[0],an_2[0]=r2_0,v2_0,a(r2_0,r1_0,m1)

    r_part[0,:,:],v_part[0,:,:] = ring0,ring0v
    a_part[0,:,:] = a_nd(r_part[0,:,:],r1_0,m1)

    for i in range(len(T)-1):
        v_1[i+1] = v_1[i] + an_1[i]*dt
        v_part[i+1,:,:] = v_part[i,:,] + a_part[i,:,:]*dt
        r_1[i+1] = r_1[i] + v_1[i+1]*dt
        tau[i] = torque(r_1[i],r_part[i,:,:],m2)
        r_part[i+1,:,:] = r_part[i,:,:] + v_part[i+1,:,:]*dt
        an_1[i+1] = a_total(r_1[i+1], r_part[i+1,:,:])
        a_part[i+1,:,:] = a_nd(r_part[i+1,:,:], r_1[i+1,:], m1)
    return r_1,r_part,tau

def condinit(R,phis):
	pos = np.column_stack([R*np.cos(phis),R*np.sin(phis)])
	vel = np.column_stack([1/np.sqrt(R)*(-np.sin(phis)),1/np.sqrt(R)*np.cos(phis)])

	return pos,vel

