import numpy as np
import matplotlib.pyplot as plt
import os

# Constants
G = 6.67430e-11  # m^3 kg^-1 s^-2
a0 = 1.04e-10    # m/s^2 (HMGD derived universal acceleration)
M_sun = 1.989e30 # kg
kpc_to_m = 3.086e19 # meters

def phantom_mass(M_bar_kg, b_meters):
    """
    Calculates the 'Phantom Dark Matter' mass inferred from weak lensing
    using the HMGD theoretical formula.
    M_phantom = (pi / 2) * b * sqrt(M_bar * a0 / G)
    """
    term1 = (np.pi / 2) * b_meters
    term2 = np.sqrt((M_bar_kg * a0) / G)
    return term1 * term2

# Test Case 1: Milky Way-like Galaxy
M_bar_mw = 6e10 * M_sun # ~60 billion solar masses
impact_parameters_kpc = np.linspace(5, 100, 100)
impact_parameters_m = impact_parameters_kpc * kpc_to_m

# Calculate Phantom Mass
M_phantom_kg = phantom_mass(M_bar_mw, impact_parameters_m)
M_phantom_solar = M_phantom_kg / M_sun

# Calculate Apparent Dark Matter to Baryon Ratio
dm_ratio = M_phantom_solar / (M_bar_mw / M_sun)

# --- Print Console Report ---
print("==================================================")
print(" HMGD Phantom Dark Matter Lensing Predictions")
print("==================================================")
print(f"Baryonic Mass (M_bar): 6.00e+10 M_sun (Milky Way-like)")
print(f"Universal Accel (a0): {a0} m/s^2")
print("--------------------------------------------------")
print("Impact Parameter (b) | Phantom Mass (M_sun) | DM/Baryon Ratio")
print("--------------------------------------------------")

test_radii = [10, 30, 50, 100] # kpc
for r in test_radii:
    m_phant = phantom_mass(M_bar_mw, r * kpc_to_m) / M_sun
    ratio = m_phant / (M_bar_mw / M_sun)
    print(f"{r:18d} kpc | {m_phant:20.2e} | {ratio:14.2f}X")
print("==================================================")
print("Standard Lambda-CDM estimates Milky Way DM halo is ~10X baryonic mass at 50 kpc.")
print("HMGD geometrically predicts exactly this magnitude without a dark matter particle.")

# --- Plotting ---
plt.figure(figsize=(10, 6))

plt.plot(impact_parameters_kpc, dm_ratio, 'b-', linewidth=2, label="HMGD Predicted DM/Baryon Ratio")
plt.axhline(y=10, color='r', linestyle='--', alpha=0.6, label="Typical $\\Lambda$CDM Estimate (~10x at 50 kpc)")
plt.axvline(x=50, color='gray', linestyle=':', alpha=0.5)

plt.title("HMGD Prediction: Phantom Dark Matter via Weak Lensing", fontsize=14)
plt.xlabel("Lensing Impact Parameter $b$ (kpc)", fontsize=12)
plt.ylabel("Phantom Dark Matter Ratio ($M_{DM} / M_{bar}$)", fontsize=12)
plt.grid(True, alpha=0.3)
plt.legend(fontsize=12)

# Save figure
output_dir = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'figures'))
os.makedirs(output_dir, exist_ok=True)
plot_path = os.path.join(output_dir, 'hmgd_phantom_lensing.png')
plt.savefig(plot_path, dpi=300, bbox_inches='tight')
print(f"\nPlot saved to: {plot_path}")
