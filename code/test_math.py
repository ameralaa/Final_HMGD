import sympy as sp  
r = sp.symbols('r', real=True, positive=True)  
A = sp.symbols('A', real=True, positive=True)  
phi_prime = A / r  
box_phi = (1/r**2) * sp.diff(r**2 * phi_prime, r)  
print("Box(phi) =", box_phi)  
dV_dphi = A / r**2  
phi = sp.symbols('phi', real=True)  
r_expr = sp.exp(phi / A)  
dV_dphi_expr = dV_dphi.subs(r, r_expr)  
print("dV/dphi(phi) =", dV_dphi_expr)  
V_phi = sp.integrate(dV_dphi_expr, phi)  
print("V(phi) =", V_phi)  
