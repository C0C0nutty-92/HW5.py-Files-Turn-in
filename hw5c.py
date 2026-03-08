# region imports
import numpy as np
from scipy.integrate import solve_ivp
import matplotlib.pyplot as plt
# endregion

# region functions
def ode_system(t, X, y, A, m, Kvalve, ps, rho, beta, V, pa):
    x = X[0]
    xdot = X[1]
    p1 = X[2]
    p2 = X[3]

    xddot = (p1 - p2) * A / m
    p1dot = (y * Kvalve * (ps - p1) - rho * A * xdot) * beta / (V * rho)
    p2dot = -(y * Kvalve * (p2 - pa) - rho * A * xdot) * beta / (rho * V)

    return [xdot, xddot, p1dot, p2dot]

    #state variables
    #X[0]=x
    #X[1]=xdot
    #X[2]=p1
    #X[3]=p2

    #calculate derivitives
    #conveniently rename the state variables
    x = X[0]
    xdot = X[1]
    p1 = X[2]
    p2 = X[3]

    #use my equations from the assignment
    xddot = (p1 - p2) * A / m
    p1dot = (y * Kvalve * (ps - p1) - rho * A * xdot) * beta / (V * rho)
    p2dot = -(y * Kvalve * (p2 - pa) - rho * A * xdot) * beta / (rho * V)

    #return the list of derivatives of the state variables
    return [xdot, xddot, p1dot, p2dot]

def main():
    #After some trial and error, I found all the action seems to happen in the first 0.02 seconds
    t=np.linspace(0,0.02,200)
    #myargs=(A, Cd, Ps, Pa, V, beta, rho, Kvalve, m, y)
    myargs=(4.909E-4, 0.6, 1.4E7,1.0E5,1.473E-4,2.0E9,850.0,2.0E-5,30, 0.002)
    #because the solution calls for x, xdot, p1 and p2, I make these the state variables X[0], X[1], X[2], X[3]
    #ic=[x=0, xdot=0, p1=pa, p2=pa]
    y =  0.002
    pa = 101325
    ic = [0, 0, pa, pa]
    #call odeint with ode_system as callback
    # model parameters
    A = 1e-3
    m = 1
    Kvalve = 1e-4
    ps = 2e7
    rho = 850
    beta = 1e9
    V = 1e-3
    sln = solve_ivp(ode_system, [0, 5], ic, t_eval=t, args=(y, A, m, Kvalve, ps, rho, beta, V, pa))

    #unpack result into meaningful names
    xvals=sln.y[0]
    xdot=sln.y[1]
    p1=sln.y[2]
    p2=sln.y[3]

    #plot the result
    plt.subplot(2, 1, 1)
    plt.subplot(2, 1, 1)
    plt.plot(t, xvals, 'r-', label='$x$')
    plt.ylabel('$x$')
    plt.legend(loc='upper left')

    ax2=plt.twinx()
    ax2.plot(t, xdot, 'b-', label=r'$\dot{x}$')
    plt.ylabel(r'$\dot{x}$')
    plt.legend(loc='lower right')

    plt.subplot(2,1,2)
    plt.plot(t, p1, 'b-', label='$P_1$')
    plt.plot(t, p2, 'r-', label='$P_2$')
    plt.legend(loc='lower right')
    plt.xlabel('Time, s')
    plt.ylabel('$P_1, P_2 (Pa)$')

    plt.show()
# endregion

# region function calls
if __name__=="__main__":
    main()
# endregion