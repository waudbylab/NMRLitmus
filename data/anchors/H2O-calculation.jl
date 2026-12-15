
# H2O phosphate anchor calculation
# Partanen & Covington (2005), Parts 1 and 2
#
# PROVISIONAL:
# - Ionic strength approximated as NaCl concentration.
# - Molarity approximated as molality.
# - Debye-Huckel parameter interpolated from published values.
# - Phosphate and other buffer contributions neglected.

temperatures_K = [283, 298, 310, 323]
ionic_strengths_M = [0.03, 0.18, 0.33]

# Part 1, Equation 17
function phosphate_pK2(T)
    t = T - 273.15
    lnKa2 = -16.82131 + 0.013846*t - 0.000163*t^2
    return -lnKa2 / log(10)
end

# Part 1, Equation 16
function q_Na(T)
    t = T - 273.15
    return -0.2172 + 0.005886*t - 0.000046*t^2
end

# Provisional approximation to the published
# Debye-Huckel parameter, in (mol/kg)^(-1/2).
# Part 2: 18 C = 1.1601, 37 C = 1.2001,
#         60 C = 1.2568.
# Below 18 C, this is an extrapolation.
function A_gamma(T)
    t = T - 273.15

    temperatures_C = [0, 5, 10, 15, 20, 25, 30,
                      35, 40, 45, 50, 55, 60]

    values = [1.1293, 1.1376, 1.1462, 1.1552,
              1.1646, 1.1744, 1.1848, 1.1956,
              1.2068, 1.2186, 1.2308, 1.2436,
              1.2568]

    for i in 1:(length(temperatures_C) - 1)
        if temperatures_C[i] <= t <= temperatures_C[i+1]
            fraction = (t - temperatures_C[i]) /
                       (temperatures_C[i+1] - temperatures_C[i])

            return values[i] +
                   fraction * (values[i+1] - values[i])
        end
    end

    error("Temperature outside published range: 0-60 C")
end

# Part 2, hydrogen-ion interaction assumption
theta_H_Na = 0.070

# Apparent pKa on the hydrogen-ion activity pH scale.
# Assumes NaCl dominates the ionic strength.
function phosphate_pKa_apparent(T, I_m)
    B_A = 1.3
    sqrtI = sqrt(I_m)

    ln_activity_ratio =
        -3 * A_gamma(T) * sqrtI / (1 + B_A * sqrtI) +
        (q_Na(T) - theta_H_Na) * I_m

    return phosphate_pK2(T) +
           ln_activity_ratio / log(10)
end

println("Validation at 25 C, zero ionic strength:")
println(round(phosphate_pKa_apparent(298.15, 0.0), digits=4))

println("\nPROVISIONAL apparent phosphate pKa values:")

for I_m in ionic_strengths_M
    for T in temperatures_K
        pKa = phosphate_pKa_apparent(T, I_m)
        println(
            T, " K, I = ", I_m,
            " mol/kg: ", round(pKa, digits=4)
        )
    end
end

function b_H_Cl(T)
    t = T - 273.15
    return 0.30645 - 0.001006*t
end

function phosphate_Km2(T, I_m)
    sqrtI = sqrt(I_m)

    # Published Hückel parameters
    B_H = 1.4
    B_A = 1.3

    # Thermodynamic dissociation constant
    lnKa2 = -phosphate_pK2(T) * log(10)

    # Part 2, Equation 18
    lnKm2 = lnKa2 +
        A_gamma(T) * sqrtI *
        (1 / (1 + B_H*sqrtI) +
         3 / (1 + B_A*sqrtI)) -
        (b_H_Cl(T) + q_Na(T)) * I_m

    return exp(lnKm2)
end

println("\nValidation against Part 2, Table 3:")
println("25 C, I = 0.20 mol/kg")

calculated = 1e8 * phosphate_Km2(298.15, 0.20)
published = 22.8

println("Calculated: ", round(calculated, digits=2))
println("Published:  ", published)
println("Difference: ", round(calculated - published, digits=2))

# Molarity-to-molality conversion check
# Provisional assumption: ionic strength is due to NaCl.
# Density = 1.000 kg/L for this initial estimate.

M_NaCl = 0.05844  # kg/mol
density = 1.000   # kg/L, provisional

println("\nMolarity-to-molality comparison:")

for I_M in ionic_strengths_M
    I_m = I_M / (density - I_M * M_NaCl)

    percent_difference = 100 * (I_m - I_M) / I_M

    println(
        "I = ", I_M, " mol/L",
        " -> ", round(I_m, digits=5), " mol/kg",
        " (difference = ",
        round(percent_difference, digits=3), "%)"
    )
end

# Sensitivity of apparent pKa to the
# provisional molarity-to-molality conversion

println("\nEffect of molality conversion on apparent pKa:")

for I_M in ionic_strengths_M
    I_m = I_M / (density - I_M * M_NaCl)

    for T in temperatures_K
        pKa_original = phosphate_pKa_apparent(T, I_M)
        pKa_converted = phosphate_pKa_apparent(T, I_m)

        difference = pKa_converted - pKa_original

        println(
            T, " K, I = ", I_M,
            ": delta pKa = ",
            round(difference, digits=5)
        )
    end
end

# Compare calculated apparent pKa with H2O.toml placeholder
# Differences use the original molality approximation.

using TOML

anchor_path = joinpath(@__DIR__, "H2O.toml")
anchor = TOML.parsefile(anchor_path)

println("\nComparison with existing H2O.toml:")

for row in anchor["rows"]
    T, I, placeholder = row

    local calculated = phosphate_pKa_apparent(T, I)
    difference = calculated - placeholder

    println(
        T, " K, I = ", I,
        ": placeholder = ", round(placeholder, digits=4),
        ", calculated = ", round(calculated, digits=4),
        ", difference = ", round(difference, digits=4)
    )
end

# Generate proposed H2O.toml rows
# Provisional: NaCl-dominated ionic strength,
# molarity approximated as molality.

println("\nProposed H2O.toml rows:")

for I in ionic_strengths_M
    for T in temperatures_K
        pKa = phosphate_pKa_apparent(T, I)

        println(
            "  [", T, ", ", I, ", ",
            round(pKa, digits=4), "],"
        )
    end
end
