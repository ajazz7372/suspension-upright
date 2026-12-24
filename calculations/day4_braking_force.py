# Day 4: Braking force estimate
# Assumptions (to validate in project brief, Day 6):
# - Vehicle mass range: 250-300 kg (Formula Student scale, assumed)
# - Deceleration range: 1.0g to 2.0g (assumed)
# - g = 9.81 m/s^2

g_m_s2 = 9.81
mass_kg_values = [250, 275, 300]
decel_g_values = [1.0, 1.5, 2.0]
def braking_force_n(mass_kg, decel_g):
    decel_m_s2 = decel_g * g_m_s2
    return mass_kg * decel_m_s2
print("mass_kg  decel_g  braking_force_n")
for mass_kg in mass_kg_values:
    for decel_g in decel_g_values:
        force_n = braking_force_n(mass_kg, decel_g)
        print(mass_kg, decel_g, round(force_n, 1))