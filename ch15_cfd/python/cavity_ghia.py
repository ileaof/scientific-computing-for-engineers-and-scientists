"""Chapter 15 - Lid-driven cavity (vorticity-streamfunction) vs Ghia et al. (1982).
Re=100 on a 129x129 grid; compares centerline u to the benchmark."""
import numpy as np

def cavity(N=129, Re=100.0, iters=40000, tol=1e-7):
    h = 1.0 / (N - 1); dt = 0.2 * min(h * h * Re / 4, h)
    psi = np.zeros((N, N)); w = np.zeros((N, N))
    for it in range(iters):
        for _ in range(30):                       # streamfunction Poisson (Jacobi)
            psi[1:-1,1:-1] = 0.25*(psi[2:,1:-1]+psi[:-2,1:-1]
                                   +psi[1:-1,2:]+psi[1:-1,:-2]+h*h*w[1:-1,1:-1])
        wn = w.copy()
        wn[0,:]  = -2*psi[1,:]/h**2               # walls (Thom)
        wn[-1,:] = -2*psi[-2,:]/h**2
        wn[:,0]  = -2*psi[:,1]/h**2
        wn[:,-1] = -2*psi[:,-2]/h**2 - 2/h        # moving lid, u=1
        u =  (psi[1:-1,2:]-psi[1:-1,:-2])/(2*h)
        v = -(psi[2:,1:-1]-psi[:-2,1:-1])/(2*h)
        conv = u*(w[2:,1:-1]-w[:-2,1:-1])/(2*h) + v*(w[1:-1,2:]-w[1:-1,:-2])/(2*h)
        diff = (w[2:,1:-1]+w[:-2,1:-1]+w[1:-1,2:]+w[1:-1,:-2]-4*w[1:-1,1:-1])/h**2
        wn[1:-1,1:-1] = w[1:-1,1:-1] + dt*(-conv + diff/Re)
        change = np.max(np.abs(wn - w)); w = wn
        if it > 100 and change < tol: break
    mid = N // 2; y = np.linspace(0, 1, N)
    u_full = np.zeros(N)
    u_full[1:-1] = (psi[mid,2:]-psi[mid,:-2])/(2*h); u_full[-1] = 1.0
    return y, u_full, it, change

if __name__ == "__main__":
    y, u, it, ch = cavity()
    gy = np.array([0,0.0547,0.0625,0.0703,0.1016,0.1719,0.2813,0.4531,0.5,
                   0.6172,0.7344,0.8516,0.9531,0.9609,0.9688,0.9766,1.0])
    gu = np.array([0,-0.03717,-0.04192,-0.04775,-0.06434,-0.1015,-0.15662,-0.2109,
                   -0.20581,-0.13641,0.00332,0.23151,0.68717,0.73722,0.78871,0.84123,1.0])
    ui = np.interp(gy, y, u)
    print(f"converged it={it} residual={ch:.1e}")
    print(f"{'y':>7}{'Ghia':>10}{'ours':>10}{'diff':>9}")
    for a, b, c in zip(gy, gu, ui):
        print(f"{a:7.4f}{b:10.5f}{c:10.5f}{c-b:9.4f}")
    print("max |diff| =", np.max(np.abs(ui - gu)))
