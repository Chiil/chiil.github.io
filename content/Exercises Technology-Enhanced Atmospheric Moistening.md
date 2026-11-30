# X. Exercises Technology-Enhanced Atmospheric Moistening

## X.1. Introduction 
With freshwater scarcity a pressing issue, new ways of increasing freshwater availability are being researched. One such idea is using technologies to enhance the atmospheric moisture content by evaporating seawater. The goal is to stimulate precipitation downwind over coastal drylands (1). Two different types of technologies are considered (Figure 1):
1. A spray technology where seawater droplets are sprayed and they evaporate by using heat from the atmosphere.
2. A interfacial solar evaporation technology where solar radiation is localized on a dark surface which is kept saturated with water.

To investigate the effect of enhanced moistening on the ABL, the Large Eddy Simulation (LES) code microHH is used (2). In LES the Navier-Stokes equations are solved numerically on a grid where the smallest eddies are parametrized. In the current setup, the grid resolution in all directions (x, y, z) is 10 m. We consider a typical marine boundary layer near the Spanish Mediterranean coast, with a wind velocity $u=4$ m/s. The sea surface is modelled as a flat surface with a low roughness length, a constant temperature and specific humidity at saturation.

There are two atmospheric cases: a mean atmosphere case "MEAN" and a dry-hot case "DRYHOT" where the specific humidity is decreased with 5 g/kg and the atmospheric temperature is increased with 3 K. Furthermore, per case there are three different model runs: 1. a reference run "REF", 2. a run with a spray technology "SPR" which is implemented as a strong source of rain droplets at $x=1$ km, $z=100$ m, 3. a run with a solar technology "SOL" which is implemented as a heated surface from $x:0-1$ km where the surface temperature is calculated from the surface energy balance. The technologies span the whole domain width in the y-direction. We analyze the time-mean (5 minutes), y-mean results.

![Technologies.png]
*Figure 1: Two technology types considered to enhance atmospheric moisture. Adapted from (1).*

**References**
1.  Warnau, S. N.; Theeuwen, J. J. E.; Sadeghi, G.; Benedict, I.; Hamelers, B. H. V. M.; van Heerwaarden, C. C. Technology-Enhanced Atmospheric Moistening (TEAM) for More Precipitation: A Perspective. Environ. Sci. Technol. 2025. https://doi.org/10.1021/acs.est.5c06428.
2. van Heerwaarden, C. C.; van Stratum, B. J. H.; Heus, T.; Gibbs, J. A.; Fedorovich, E.; Mellado, J. P. MicroHH 1.0: A Computational Fluid Dynamics Code for Direct Numerical Simulation and Large-Eddy Simulation of Atmospheric Boundary Layer Flows. Geoscientific Model Development 2017, 10 (8), 3145–3165. https://doi.org/10.5194/gmd-10-3145-2017.

## X.2.
Look at the potential temperature and specific humidity fields of the reference runs of the two atmospheric cases.

<iframe src="Fig1.html" style="width:100%; height:500px;"></iframe>

a) How would you describe the ABL in each case? What mechanism explains the state of the ABL in each case?
>[!admonition]- Answer
> MEAN case: Mixed ABL of approximately 400 m. Mixed by shear (surface fluxes are low over the sea).
> 
> DRYHOT case: Still there is a mixed layer (up to 350 m), but now we observe a shallow (approximately 90 m) stable layer with lower temperatures and higher humidity. It forms because the atmosphere is warmer than the sea surface in this case, resulting in a heat flux into the surface.

Now take a look at the turbulent heat and moisture fluxes ($\overline{w' \theta'}$ and $\overline{w' q'}$).

<iframe src="Fig2.html" style="width:100%; height:500px;"></iframe>


b) For the MEAN case, why is the humidity flux positive throughout the ABL, while the heat flux is positive in the lower part, and negative in the upper part?

>[!admonition]- Answer
> In the case of turbulent transport of heat a positive flux shows either warm air transport upwards or cold air downwards, while a negative flux shows warm air transport downwards or cold air transport upwards. In this case, the surface is heating the atmosphere slightly resulting in $\overline{w' \theta'} > 0$ while we have warm air entrainment into the ABL from the top resulting in $\overline{w' \theta'} < 0$.
> 
> In the case of turbulent transport of moisture we have either moist air transport upwards or dry air downwards when the flux is postive, or dry air upwards or moist air downwards for negative fluxes. Since moisture is added from the surface and dry air is entrained into the ABL from the top  $\overline{w' q'} > 0$ in the whole ABL.

c) For the DRYHOT case, considering the fluxes, how would you describe the mixed layer (up to 350 m)?
>[!admonition]- Answer
> The mixed layer is a residual layer, since it is not directly impacted by the surface fluxes.

## X.3 
Now we will investigate what happens with the ABL when we add moisture with a spraying technology (SPR) or an interfacial solar evaporation technology (SOL). Remember how the different technologies are implemented in the model and look at the figures below.

<iframe src="Fig3.html" style="width:100%; height:500px;"></iframe>

Both technologies have the goal to increase the humidity of the ABL, but they do this in different ways.

a) How will the technologies impact the temperature? What impact will this have on the ABL in the two different cases?
Check your answers with the figures below.

<iframe src="Fig4.html" style="width:100%; height:1000px;"></iframe>


>[!admonition]- Answer
>SPR cools the atmosphere. This cooling causes the density to increase.
>- In the MEAN case a cold, moist, and stable internal boundary layer forms.
>- In the DRYHOT case, the ABL already was stable, but the stability is increased (stronger $\theta$ gradient).
>
> SOL heats the atmosphere. This heating locally increases the buoyancy.
> - In the MEAN case this increase in buoyancy causes the ABL to grow convectively. This is most clear in the difference plots (lower row) where you can see that there is cooling and moistening above 400 m. Because of the the ABL growth, warm, dry air is entrained into the ABL.
> - In the DRYHOT case, we observe that the increased buoyancy is strong enough to mix the stable ABL into the residual layer above and even a little higher, as also observed in the MEAN case.

b) Considering the part of the domain near the surface directly impacted by the enhanced moistening, determine and interpret the stability regimes in the case of the DRYHOT atmosphere for all experiments (REF, SPR, SOL). Make use of the figure below. 

>[!tip] hint
> You can zoom in to the relevant part of the domain or move your cursor to where you want to know the values to read it.
<iframe src="Fig5.html" style="width:100%; height:1000px;"></iframe>


>[!admonition]- Answer
>Calculate the flux Richardson number near the surface.
>$$\mathrm{Ri}_\text{f} = \frac{(g / \theta_\text{v}) \overline{w' \theta_\text{v}'}}{\overline{u' w'} \frac{\partial \overline{u}}{\partial z}}$$
>For the SPR experiment consider $x = [1.05, 1.15]$ km. For the SOL experiment consider $x = [0, 1]$ km.
>Obtain the values and calculate $\mathrm{Ri}_\text{f}$:
>
> | exp | thetav [K] | wthetav [K m/s] | uw [m2/s2] | dudz [m/s/m] | Rif       | shear term [m2/s-3] | buoy term [m2/s-3] |
> | --- | ---------- | --------------- | ---------- | ------------ | --------- | ------------------- | ------------------ |
> | REF | 3.01E+02   | -1.29E-05       | -3.64E-04  | 4.00E-03     | 2.88E-01  | -1.46E-06           | -4.21E-07          |
> | SPR | 3.00E+02   | -6.29E-02       | -8.61E-02  | 7.63E-03     | 3.14E+00  | -6.57E-04           | -2.06E-03          |
> | SOL | 3.02E+02   | 1.73E-02        | -7.80E-03  | 2.74E-03     | -2.62E+01 | -2.14E-05           | 5.61E-04           |
> 
> Interpretation:
> 
> | Experiment | Rif value                 | Interpretation                                                           |
> | ---------- | ------------------------- | ------------------------------------------------------------------------ |
> | REF        | 0< Rif < 1                | Statically stable, dynamically unstable flow                             |
> | SPR        | Rif > 1                   | Statically and dynamically stable flow                                   |
> | SOL        | Rif < 0                   | Statically and dynamically unstable flow                                 |
> 
> In the SPR experiment, the strong negative buoyancy flux dominates ($\overline{w'\theta_v'}$). Furthermore, the wind shear ($du/dz$) almost doubles, but this is not enough to overcome the enhanced stability from the strong negative buoyancy flux.
> In the SOL experiment, the strong surface warming causes a positive buoyancy flux, making the flow statically unstable.


Lastly, take a look at the TKE change of the two experiments for the DRYHOT case.

<iframe src="Fig6.html" style="width:100%; height:500px;"></iframe>


c) While the SPR and SOL experiments have opposite impacts on the stability of the ABL, they both increase TKE. Explain how this is possible.
>[!tip] hint
> You can change the variable plotted in the figure above to look at the different components of TKE.

>[!admonition]- Answer
>- SPR: Enhanced windshear increases the variance of the streamwise velocity ($\overline{u'u'}$), enhancing TKE.
>- SOL: Enhanced surface heating increases buoyancy over the technology enhancing convection, which increases the variance of the vertical velocity ($\overline{w'w'}$), enhancing TKE. We also observe TKE increase near the surface similar to the SPR case. However, in this case the enhanced vertical mixing reduces the windshear near the surface, so there must be a different mechanism at play. The explanation can be found in the downward transport of the faster air itself which increases the streamwise wind variance.

