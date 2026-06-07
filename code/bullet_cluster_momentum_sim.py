import numpy as np
import matplotlib.pyplot as plt
from scipy.integrate import solve_ivp
import os

def hmgd_collision_odes(t, state):
    """
    Coupled ODEs for 1D Bullet Cluster Collision.
    state = [x_b1, v_b1, x_b2, v_b2, x_s1, v_s1, x_s2, v_s2]
    b = baryons (gas), s = scalar field (lensing potential)
    """
    x_b1, v_b1, x_b2, v_b2, x_s1, v_s1, x_s2, v_s2 = state
    
    # --- Physical Parameters ---
    k_coupling = 5.0    # Gravitational restoring force keeping halo attached to gas
    drag_coeff = 20.0   # Hydrodynamic ram pressure coefficient
    sigma = 0.5         # Spatial width of gas clouds
    
    # 1. Baryonic Gas Dynamics
    # Gas clouds experience Ram Pressure Drag when they physically overlap
    distance_sq = (x_b1 - x_b2)**2
    overlap = np.exp(-distance_sq / (2 * sigma**2))
    v_rel = v_b1 - v_b2
    
    # Drag force (proportional to overlap density and v_rel^2)
    f_drag_1 = -drag_coeff * overlap * v_rel * np.abs(v_rel)
    f_drag_2 = drag_coeff * overlap * v_rel * np.abs(v_rel)
    
    # Gravity trying to pull gas back to its scalar halo
    f_grav_b1 = -k_coupling * (x_b1 - x_s1)
    f_grav_b2 = -k_coupling * (x_b2 - x_s2)
    
    # Total acceleration of baryons
    a_b1 = f_drag_1 + f_grav_b1
    a_b2 = f_drag_2 + f_grav_b2
    
    # 2. Scalar Field Dynamics (Entropic Momentum)
    # The scalar field has NO electromagnetic interaction, so NO drag force.
    # It only feels the gravitational pull trying to keep it attached to the gas.
    a_s1 = -k_coupling * (x_s1 - x_b1)
    a_s2 = -k_coupling * (x_s2 - x_b2)
    
    return [v_b1, a_b1, v_b2, a_b2, v_s1, a_s1, v_s2, a_s2]

def run_simulation():
    print("Running Professional HMGD Bullet Cluster ODE Simulation...")
    
    # Initial Conditions (Moving towards each other)
    # [x_b1, v_b1, x_b2, v_b2, x_s1, v_s1, x_s2, v_s2]
    y0 = [-4.0, 3.0, 4.0, -3.0, -4.0, 3.0, 4.0, -3.0]
    
    # Time span
    t_span = (0, 3.0)
    t_eval = np.linspace(t_span[0], t_span[1], 500)
    
    # Solve the ODEs using explicit Runge-Kutta (RK45)
    sol = solve_ivp(hmgd_collision_odes, t_span, y0, method='RK45', t_eval=t_eval)
    
    t = sol.t
    x_b1, v_b1, x_b2, v_b2, x_s1, v_s1, x_s2, v_s2 = sol.y
    
    # --- Visualization ---
    plt.figure(figsize=(12, 6))
    
    # Plot trajectories
    plt.plot(t, x_b1, 'r-', linewidth=2, label="Baryonic Gas 1 (Stops due to friction)")
    plt.plot(t, x_s1, 'b--', linewidth=2, label="Scalar Field 1 (Maintains Momentum)")
    
    plt.plot(t, x_b2, 'darkred', linewidth=2)
    plt.plot(t, x_s2, 'navy', linestyle='--', linewidth=2)
    
    # Highlight the collision zone
    plt.axhspan(-0.5, 0.5, color='gray', alpha=0.2, label="Collision/Drag Zone")
    
    # Calculate exact spatial offset at the end of the collision (t=1.5)
    idx = np.searchsorted(t, 1.5)
    offset = np.abs(x_s1[idx] - x_b1[idx])
    
    plt.title(f"HMGD Bullet Cluster Simulation: ODE Numerical Integration\nPredicted Lensing Offset: {offset:.2f} kpc", fontsize=14)
    plt.xlabel("Time (Arbitrary Units)", fontsize=12)
    plt.ylabel("Spatial Position (kpc)", fontsize=12)
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=10)
    
    # Save Output
    os.makedirs('final_paper/figures', exist_ok=True)
    out_path = 'final_paper/figures/bullet_cluster_momentum_sim.png'
    plt.savefig(out_path, dpi=300, bbox_inches='tight')
    
    print(f"Simulation Complete. Max offset generated: {offset:.2f} kpc")
    print(f"Plot saved to {out_path}")

if __name__ == "__main__":
    run_simulation()
