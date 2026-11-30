def safety_index(m, z, b, T_Nm, rpm, sut, temp):
    d = m * z                                   # Step 1: pitch diameter (mm)
    Wt = 2 * (T_Nm * 1000) / d                  # Step 2: tooth load (N), T converted N·m -> N·mm
    Y = 0.154 - 0.912 / z                       # Step 3: Lewis form factor
    sigma_b = Wt / (b * m * Y)                  # Step 4: bending stress (MPa)
    sigma_allow = sut / 2.5                     # Step 5: allowable stress (MPa)

    speed_factor = 1 + 0.00005 * (rpm - 500)
    temp_factor = 1 + 0.0015 * max(temp - 40, 0)
    sigma_eff = sigma_b * speed_factor * temp_factor

    return sigma_allow / sigma_eff              # Step 6: safety index


def classify(si):
    return "Safer (Class 0)" if si >= 1.0 else "High Risk (Class 1)"


# Gear A (should give 4.94, Safer)
si_a = safety_index(m=4.0, z=36, b=30, T_Nm=60, rpm=1200, sut=700, temp=50)
print(f"Gear A: Safety Index = {si_a:.2f} -> {classify(si_a)}")

# Gear B
si_b = safety_index(m=2.5, z=24, b=20, T_Nm=150, rpm=2000, sut=500, temp=90)
print(f"Gear B: Safety Index = {si_b:.3f} -> {classify(si_b)}")



