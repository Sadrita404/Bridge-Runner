# Bridge Runner

The design uses one EMAX E3 2807 1700 KV motor, one two-blade 152.4 mm propeller and four Hitec servos. The twin arch-and-skid parts, blue crown and open center follow the selected concept. Three shelves and four removable threaded columns keep the main electronics around the rotor axis. Autorotation and position hold are outside this configuration.

## Airframe revision

The 33 mm crown band has a 2.2 mm inlet radius. Its rounded upper lip opens outward from the 163 mm cylindrical bore and leaves the original blade-tip clearance. Four tapered spokes direct less material into the rotor disk. Their top edges have 0.85 mm chamfers and the motor plate and fastener lands retain their original mounting geometry. The vanes use 0.5 mm edge rounds and retain their 2.2 mm midsection thickness and stock horn fit. Two 12 × 43 mm openings in the electronics shelf and two 34 × 15 mm openings in the battery tray save material while keeping their attachment areas. The ESC signal lead routes through the right shelf opening and inside the vane array.

| Comparison | Previous | Revised |
|---|---:|---:|
| Crown footprint seen from above within the rotor disk | 2,766 mm² | 2,501 mm² |
| Whole assembly footprint within the rotor disk, excluding the propeller | 11,374 mm² | 11,352 mm² |
| Printed solid volume including all repeated parts | 231.5 cm³ | 221.4 cm³ |

CAD shows 9.6% less crown area in the disk and 4.4% less total printed solid volume. The area comparison projects the CAD surfaces straight down and counts each covered point in the 152.4 mm disk once. Other components overlap the crown when seen from above, so the assembly-wide change is smaller. These are geometry measurements. Use the restrained comparison in the build guide to measure thrust per watt and yaw reserve. The removed volume represents about 13 g of fully dense PETG at 1.27 g/cm³. The weight difference of the actual prints depends on the slicer settings.

## Rebuild

Run `python -B bridge_runner.py` with Python 3.12 and CadQuery 2.8.0. It exports the colored STEP and the print-oriented meshes. Run `python -B render_manual.py` with VTK, Matplotlib and Pillow to regenerate the manual views and wiring diagram. An offscreen EGL renderer can be selected with `VTK_DEFAULT_OPENGL_WINDOW=vtkEGLRenderWindow`. The CAD assembly is in millimeters, with the skids at Z=0 and the front toward −Y.

The controller uses ArduCopter. The included parameter file covers configuration for the bench. It contains no tuned gains, automatic flight or generic multirotor configuration. ArduCopter 4.7.3 source commit `d9c5097c3d8333435712ffed86bca8ce00c4bb46` allocates the SingleCopter motor class when `FRAME_CLASS` is 8. The source assigns four independent flap outputs and the lift ESC output. The SpeedyBeeF405WING release target publishes this board's firmware. Confirm the actual configuration and controls on the bench before installing the propeller.

## Digital checks

| Check | Result |
|---|---|
| Assembly STEP | Reopened successfully as valid solid geometry. Overall bounds approximately 172.3 × 196.0 × 151.9 mm. |
| Rotor | Nominal diameter 152.4 mm in a 163 mm ring bore. Radial margin 5.3 mm. A Ø152.4 × 7 mm representative blade envelope at Z=136–143 had no printed-part intrusion. |
| Vane motion | Checked −35° to +35° in 5° steps for all four vanes against frame, hardware and cable envelopes and checked paired vane travel at the same increments. The revised ESC signal route is at least 14.9 mm from the vanes at sampled angles. The closest modeled cable is the power input negative lead, 1.2 mm from the left vane. The physical linkage, fastener projection, flex and wiring still need a sweep test. |
| Print meshes | Ten unique meshes reopened as watertight pieces in print orientation. The FDM print check reported zero findings. The largest part by length is a 196 mm skid. |

Purchased parts are simplified representations. The motor has a sourced 19 × 19 mm M3 pattern, Ø34.8 mm envelope and M5 shaft. The exact propeller hub stack and thread depth still need a dry fit. Controller hole positions use a transfer-drilled shelf. The servo saddle has elongated tab windows and the vane root uses a transfer-drilled stock horn. The transfer-drilled M2 hardware is documented in the guide and buy list. Final screw and horn positions depend on the actual parts. Cable solids indicate proposed routes. Their bend radii, plug insertion envelopes and lengths need a physical check. Battery size is based on the maker's published 82 × 39 × 24 mm nominal dimensions and allowance for variation.

## Lift and steering

A 152.4 mm disk has about 0.0182 m² of swept area. At 0.60 kg indicative all-up mass, weight is 5.9 N. A preliminary thrust margin of 1.5 times weight gives a loaded target of 8.8 N, or 0.90 kgf. At sea-level density the ideal induced power at that weight is about 68 W, before propeller, motor, duct and vane losses. This is a lower bound on lift power. Rotor reaction torque and available vane torque depend on RPM, slipstream contraction and the actual vane angles. EMAX publishes motor test results for other propeller combinations. The selected two-blade propeller and assembled vanes require a measured thrust and yaw test. The guide gives the stopping conditions and physical checks.

Exact product references and any checked seller offers are in the guide and parts list. Delivery to India for overseas listings and the 4S pack remains unconfirmed. No purchase or physical test has been made.

- [ArduCopter 4.7.3 source for SingleCopter frame selection](https://github.com/ArduPilot/ardupilot/blob/d9c5097c3d8333435712ffed86bca8ce00c4bb46/ArduCopter/system.cpp)
- [Flight controller layout and limitations](https://ardupilot.org/plane/docs/common-speedybeef405wing.html)
- [SingleCopter layout and motion tests](https://ardupilot.org/copter/docs/singlecopter-and-coaxcopter.html)
