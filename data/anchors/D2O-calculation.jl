# Candidate phosphate anchors, pD scale. Review assumptions before merging.
# Gary, Bates & Robinson (1964), JPC 68, 3806, eq 6.
# Partanen & Covington (2005), JCED 50, 1502 and 2065.
# Density: linear interpolation of tabulated approximate IAPWS grid values
# https://www.firgelliauto.com/blogs/engineering-calculators/heavy-water-thermophysical-properties-calculator
# EOS reference: https://doi.org/10.1063/1.5053993
# Permittivity: interpolation of NBS Malmberg data, 1958, J Res NBS 60, 609.
using Printf, TOML
function interp(x, xs, ys)
    j = clamp(searchsortedlast(xs,x),1,length(xs)-1)
    ys[j]+(ys[j+1]-ys[j])*(x-xs[j])/(xs[j+1]-xs[j])
end
rho(T)=interp(T-273.15,[5.,10.,20.,25.,40.,60.],[1.105515,1.105911,1.105336,1.104468,1.099999,1.090614])
epsD(T)=interp(T-273.15,[4.,15.,25.,50.],[85.88,81.62,77.94,69.47])
pK(T)=2202.11/T-5.9823+0.0213887*T
qNa(t)=-0.2172+0.005886*t-0.000046*t^2
# Retain empirical Hückel denominator 1.3; transfer H2O interactions.
# A and B are solvent-dependent; B is reported but not used to rescale
# the empirical denominator (alternative convention requires agreement).
function dh(T)
    A=1.82483e6*sqrt(rho(T))/(epsD(T)*T)^1.5
    B=50.2916*sqrt(rho(T)/(epsD(T)*T))
    A,B
end
function correction(A,Im,mNa,mK,mHA,mA,t)
    (-3*A*log(10)*sqrt(Im)/(1+1.3*sqrt(Im))+(qNa(t)-0.070)*mNa+(0.40-0.012)*mK-(mHA-mA))/log(10)
end
# Reproduce Part 2 Table 5, I1 at 25 C.
h2o=(16.82131-0.013846*25+0.000163*25^2)/log(10)+correction(0.5108,0.1,0.05,0.025,0.025,0.025,25.)
@assert abs(h2o-6.857)<0.002
@printf("H2O validation: %.6f (published 6.857)\n",h2o)
# Nominal total I retained from experimental metadata. At equal phosphate
# species the actual phosphate contribution is 25 mM, not 30 mM,
# assuming Na2DPO4 acidified with DCl. The nominal I is a convention.
# Approximate molality using pure solvent density; neglect solute volume.
rows=Vector{Vector{Float64}}()
for I in [0.03,0.18,0.33], T in [283.,298.,310.,323.]
    A,B=dh(T)
    Im=I/rho(T)
    mNa=(I-0.03+0.020)/rho(T)
    mHA=mA=0.005/rho(T)
    v=pK(T)+correction(A,Im,mNa,0.,mHA,mA,T-273.15)
    push!(rows,[T,I,round(v,digits=5)])
    @printf("%.0f K | %.2f M | rho %.6f | A %.6f | B %.6f | pKa %.5f\n",T,I,rho(T),A,B,v)
end
# Write candidate separately to avoid overwriting existing anchors.
path=joinpath(@__DIR__,"D2O-candidate.toml")
open(path,"w") do io
    println(io,"# Candidate apparent phosphate pKa2 on pD scale; review assumptions in D2O-calculation.jl")
    TOML.print(io,Dict("buffer"=>"phosphate","site"=>2,"source"=>"Gary et al. (1964); Partanen and Covington (2005), H2O interaction parameters transferred to D2O; approximate solvent properties and nominal ionic strengths.","rows"=>rows))
end
@assert length(TOML.parsefile(path)["rows"])==12
println("Written: ",path)
