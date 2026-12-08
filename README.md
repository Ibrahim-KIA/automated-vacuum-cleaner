# WSTAR Technologies | Automated Vacuum Cleaner
## Bench engineering, Rev C investigation

**Status:** This pack advances the physical test design. No hardware has been fabricated or tested. In the previous project, CAD verified geometry and the simulator verified a path; neither measured suction. Do not use the simulation percentage as a product specification.

### Verified design inputs and unresolved interfaces
- The original guide specifies a 300 mm body, 220 mm differential-drive track and 65 mm wheel diameter. The rebuilt nominal CAD has a 20 × 174 mm intake throat at a 3.5 mm floor gap. The design lacks a validated path from intake through sealed bin, filter and blower.
- The old [Pololu 3242](https://www.pololu.com/product/3242) is discontinued. The maker points to [4866](https://www.pololu.com/product/4866), a 25 × 69 mm 12 V candidate rated 100 RPM no-load, 1.8 A extrapolated stall per motor. The prior 66 mm sweep and mount blocks are not a fit check for this part. A 65 mm tire at 0.26 m/s requires 76.39 RPM; 100 RPM is 0.3403 m/s before load. These are geometric/rating calculations, not measured speed. Verify the candidate's measured dimensions, cable exit, continuous current and loaded speed before design release. The two-drive 3.6 A stall extrapolation is not a continuous rating or a fuse choice; the blower and controls are excluded.
- The prior 103 mm height includes an unselected 14 mm sensor envelope. The original [RPLIDAR A1](https://www.slamtec.com/en/lidar/a1spec) is 55 mm high, so its nominal stack on the 89 mm shell is already 144 mm. The old render cannot be used to claim clearance with that sensor installed.

### First physical experiment: compare pickup gap at fixed speed
1. Use the 2.5, 3.5 and 4.5 mm passive coupons. Each reproduces the 20 × 174 mm throat; hard skids posit a repeatable clearance, not a prototype door threshold. The STEP solids passed round-trip and STL closure checks. Measure the printed gap and throat before trusting CAD. Keep the higher-level robot out of this first test.
2. Use a supervised, guarded, low-voltage test stand with an already enclosed, appropriately rated vacuum/blower module, dust bin and filter. Use the same sealed external plenum and filtration for all coupons. The coupon is not a manifold or guard. Choose nonhazardous coarse debris (e.g., counted and weighed dry rice), not airborne fine dust. Confirm unpowered safe stop separately before powered work; no battery charging, wall use or autonomous travel here.
3. On the same smooth tile and the same straight pass, randomize five repeat trials per gap. Use 0.15 m/s as the test speed, record the measured gap, and weigh seeded material, bin gain, floor leftovers and shoe residue separately. Run suction-off controls to identify redistribution without pickup. Do not report that deposited debris was collected merely because it moved.
4. Use a scale with resolution at most 1% of the seeded mass. Flag a trial when gap differs by more than 0.25 mm, speed by more than 10%, or recovered mass does not close within 10%. Record input watts and time as a comparison, not a runtime promise. Review median pickup, spread and snagging; if the narrow gap clogs or contacts the floor, prefer the larger gap or redesign the intake. Do not choose a gap from the simulation.

### Evidence and workflow
- FCStd, STEP, STL and geometry-check JSON are in results/.
- `python bench.py results/trials-template.csv` deliberately returns no measurement. Duplicate the template and fill only actual readings.
- Once a standalone suction test passes, qualify drive and e-stop on a separate low-speed bench; then lock mounts, wiring, filter seals, and bumper travel in the integrated chassis. Hold aesthetic video and buy/build decisions until these physical measurements exist.

### Reuse
The source is public for review. An open-source license has not yet been selected.
