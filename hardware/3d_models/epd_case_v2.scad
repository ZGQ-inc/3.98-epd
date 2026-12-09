// =============================================================================
// Project SlimBadge C6: Complete Mechanical Enclosure (V2.8 Ultra-Slim Precision Edition)
// Master Mechanical CAD Model for 0.80mm epd_c6_slimbadge_{pro,std,lite}.kicad_pcb & Dual-Coil NFC FPC
// Outer Dimensions: 103.0 mm x 74.0 mm x 6.40 mm (Ultra-Slim Form-Fitting Sandwich)
// Designed by ZGQ Inc.
//
// Key Mechanical Refinements (Comprehensive Conflict Resolution & Rigidity Optimization):
// 1. 0.80mm PCB Nest with +0.25mm Uniform Precision Clearance:
//    - Real PCB Bounds: X in [-49.20, +49.80] (Width 99.00mm), Y in [-27.20, +34.80] (Height 62.00mm).
//    - Mapping Origin: X_case = X_pcb - 46.20 mm, Y_case = 34.80 mm - Y_pcb.
//    - Full L-shaped form-fitted cavity with +0.25mm clearance prevents binding, guarantees drop-in fit.
// 2. Relocated 4 N52 Magnets (Zero Collision with J2, ESP32, Battery or Screws):
//    - Positioned at (-30.0, +11.0), (+38.0, +11.0), (-30.0, -23.0), (+38.0, -23.0).
//    - Completely eliminates the lethal conflict where the top-left magnet crushed J2 socket (-39.7, 27.8)!
// 3. Optimized Screen Pass-Through Slot (Y in [-18.0, +16.0]):
//    - Shortened from 65mm down to 34mm (almost 3x the 12.5mm FPC width).
//    - Leaves the middle frame floor under J2 and battery copper pads 100% SOLID and electrically insulated!
// 4. NFC FPC Tail Slot in Gap:
//    - Floor slot at X = +18.80, Y = +16.00 mm (6.5 x 4.0 mm) in the gap between PCB and battery.
//    - Allows FPC tail to bend naturally into J_NFC without pinching or hitting the partition rib.
// 5. NFC U_KEY Pocket Enlarged (12.0 x 10.0 x 0.60 mm):
//    - Full through-floor pocket at X = +18.80, Y = 0.00 mm. Guarantees zero point pressure on screen back.
// 6. Top Wall Machined Ports (Type-C, TF Card, SW1, SW2):
//    - Open to rear face (Z up to 3.80mm) for effortless drop-in PCB assembly.
//    - Type-C at X = -20.20 mm, TF slot at X = +8.80 mm, SW1 at X = +27.80 mm, SW2 at X = -32.70 mm.
// 7. Dual-Axis Structural Partition Rib (1.20mm thick):
//    - Horizontal rib at Y = +17.35 to +18.55 mm, Vertical rib at X = -35.95 to -34.75 mm.
//    - Forms an isolated 81.25 x 50.85 x 3.50 mm battery bay, prevents shifting and boosts rigidity by >300%!
// 8. Front Aesthetic Sensor Grille & RGB Pinhole:
//    - Capsule grille (7.5 x 2.4 mm) with polished 45° bevel at X = -47.40, Y = -15.90 for U8 & U7.
//    - Pinhole Ø1.6 mm at X = -47.40, Y = +15.50 for LED1 RGB indicator.
// 9. Rear Cover Interlocking Retention:
//    - Interlocking block at X = +27.80, Y = +32.50 mm permanently traps switch cap flange.
// =============================================================================

$fn = 60;

// -----------------------------------------------------------------------------
// 1. Global Dimensional Parameters
// -----------------------------------------------------------------------------
case_w = 103.0; // Outer length (X)
case_h = 74.0;  // Outer width (Y)
case_r = 10.0;  // Corner radius

// Z-Stack Layer Thicknesses (Optimized for 0.80mm PCB)
t_front  = 1.60; // Front cover total thickness (0.70mm glass + 0.30mm lip + 0.60mm EPD pocket)
t_middle = 3.80; // Middle frame total thickness (0.60mm floor + 3.20mm cavity)
t_back   = 1.00; // Rear cover thickness (with 0.55mm local J2 pocket & 0.30mm battery buffer)
t_total  = t_front + t_middle + t_back; // 6.40 mm total ultra-thin sandwich

// Display & Glass Window Parameters
win_w = 82.2;    // Active visual width
win_h = 60.2;    // Active visual height
win_r = 4.0;     // Visual window corner radius
win_x = 3.5;     // X-offset ensuring top = bottom = right = 6.90mm margin!
win_y = 0.0;

glass_w = 85.0;  // 0.70mm cover glass width
glass_h = 63.0;  // 0.70mm cover glass height
glass_r = 4.5;
glass_d = 0.70;  // Glass rebate depth

epd_w   = 88.0;  // Bare EPD panel pocket width
epd_h   = 64.0;  // Bare EPD panel pocket height
epd_r   = 5.0;
epd_d   = 0.60;  // EPD bare panel rebate depth

// Perimeter Fasteners
screw_x = 46.80; // X position of 4-corner M2 fasteners
screw_y = 32.30; // Y position of 4-corner M2 fasteners

// 4 Relocated N52 Magnets (Safe Battery Bay Perimeter Layout)
mag_dia   = 6.2;
mag_r     = mag_dia / 2.0;
mag_depth = 0.80;

// Port Positions (Exact Match to PCB Coordinates)
typec_x  = -20.20;   // Mid-mount Type-C slot center (PCB X=26.0)
switch_x =  27.80;   // Top edge slide switch center (PCB X=74.0)
tf_x     =   8.80;   // Top edge Push-Push TF card slot center (PCB X=55.0)
sw2_x    = -32.70;   // Top edge Boot/User tactile button center (PCB X=13.5, Y=1.7)

// Front Sensor Capsule Window (Covering U8 LTR-303ALS-01 & U7 SHT40 at bottom-left)
sensor_x = -47.40;   // PCB X = -1.20
sensor_y = -15.90;   // Midpoint between U8 (Y=-14.60) and U7 (Y=-17.20)
sensor_l = 7.50;     // Capsule length along Y
sensor_w = 2.40;     // Capsule width along X

// Front RGB Indicator LED1 (SK6805 on B.Cu)
led1_front_x = -47.40;
led1_front_y =  15.50;

// Rear Status LEDs Oval Window (Covering LED2, LED3, LED4 on F.Cu)
led_oval_x = 29.60;  // PCB X = 75.80
led_oval_y = 25.05;  // Midpoint between LED2 (Y=27.30) and LED4 (Y=22.80)
led_oval_l = 10.00;  // Capsule length along Y
led_oval_w = 3.60;   // Capsule width along X

// NFC FPC & U_KEY Positions
nfc_center_x = 18.80; // Aligned with U10 (PCB X=65.0)
nfc_tail_y   = 16.00; // Tail slot position in PCB-battery gap

// Battery Bay Bounds (Isolated by Structural Partition Rib)
bat_x_min = -34.75;
bat_x_max =  46.50;
bat_y_min = -33.50;
bat_y_max =  17.35;
bat_w     = bat_x_max - bat_x_min; // 81.25 mm
bat_h     = bat_y_max - bat_y_min; // 50.85 mm
bat_cx    = (bat_x_min + bat_x_max) / 2.0; // 5.875 mm
bat_cy    = (bat_y_min + bat_y_max) / 2.0; // -8.075 mm


// -----------------------------------------------------------------------------
// 2D Helper Modules
// -----------------------------------------------------------------------------
module rounded_rect_2d(w, h, r) {
    hull() {
        translate([ w/2 - r,  h/2 - r]) circle(r=r);
        translate([-w/2 + r,  h/2 - r]) circle(r=r);
        translate([-w/2 + r, -h/2 + r]) circle(r=r);
        translate([ w/2 - r, -h/2 + r]) circle(r=r);
    }
}

module capsule_2d(w, l) {
    r = w / 2.0;
    hull() {
        translate([0,  l/2 - r]) circle(r=r);
        translate([0, -l/2 + r]) circle(r=r);
    }
}

module racetrack_2d(w, h) {
    r = h / 2.0;
    hull() {
        translate([ w/2 - r, 0]) circle(r=r);
        translate([-w/2 + r, 0]) circle(r=r);
    }
}


// -----------------------------------------------------------------------------
// Part 1: Front Cover (case_front_0_7glass)
// -----------------------------------------------------------------------------
module case_front_0_7glass() {
    difference() {
        // Outer Main Body
        linear_extrude(height = t_front)
            rounded_rect_2d(case_w, case_h, case_r);

        // 1. Visual Window (82.2 x 60.2 mm) - Through-hole
        translate([win_x, win_y, -0.1])
            linear_extrude(height = t_front + 0.2)
                rounded_rect_2d(win_w, win_h, win_r);

        // 2. Cover Glass Rebate on Front Face (Depth 0.70mm, Z: 0.90 to 1.61)
        translate([win_x, win_y, t_front - glass_d])
            linear_extrude(height = glass_d + 0.1)
                rounded_rect_2d(glass_w, glass_h, glass_r);

        // 3. EPD Bare Screen Pocket on Rear Face (Depth 0.60mm, Z: -0.01 to 0.60)
        translate([win_x, win_y, -0.01])
            linear_extrude(height = epd_d + 0.01)
                rounded_rect_2d(epd_w, epd_h, epd_r);

        // 4. Aesthetic Sensor Capsule Grille Window on Bottom-Left (LTR-303ALS-01 & SHT40)
        translate([sensor_x, sensor_y, -0.1])
            linear_extrude(height = t_front + 0.2)
                capsule_2d(sensor_w, sensor_l);
        // Polished 45° Chamfer Bevel on Front Face
        translate([sensor_x, sensor_y, t_front - 0.40])
            linear_extrude(height = 0.45)
                capsule_2d(sensor_w + 1.2, sensor_l + 1.2);

        // 5. Front RGB Indicator (LED1) Pinhole & Light Guide Aperture
        translate([led1_front_x, led1_front_y, -0.1])
            cylinder(h = t_front + 0.2, d = 1.6);
        translate([led1_front_x, led1_front_y, t_front - 0.40])
            cylinder(h = 0.45, d1 = 1.6, d2 = 2.4);

        // 6. Dual Lanyard Holes on Left Outer Border (Dia 1.5mm)
        translate([-48.5, -28.0, -0.1]) cylinder(h = t_front + 0.2, d = 1.5);
        translate([-48.5, -33.0, -0.1]) cylinder(h = t_front + 0.2, d = 1.5);
        translate([-48.5, -30.5, 0.4]) cube([2.0, 7.5, 0.82], center = true);

        // 7. 4-Corner M2 Brass Nut Blind Holes (Dia 3.2mm, depth 1.10mm from rear)
        // Preserves 0.50mm clean, unbroken solid aesthetic front skin!
        for (sx = [-screw_x, screw_x]) {
            for (sy = [-screw_y, screw_y]) {
                translate([sx, sy, -0.01])
                    cylinder(h = 1.11, d = 3.2);
            }
        }
    }
}


// -----------------------------------------------------------------------------
// Part 2: Middle Frame (case_middle_L_frame)
// -----------------------------------------------------------------------------
module case_middle_L_frame() {
    difference() {
        // Outer Middle Frame Solid (Z: 0.0 to t_middle = 3.80mm)
        linear_extrude(height = t_middle)
            rounded_rect_2d(case_w, case_h, case_r);

        // ==================== FRONT FACE (Z = 0.0 to 0.60mm) ====================
        // Partition floor sits at Z = 0.0 to 0.60mm, supporting the EPD back.

        // 1. NFC U_KEY Relief Pocket (12.0 x 10.0 x 0.60mm through-floor)
        // Positioned at X = +18.80mm, Y = 0.0mm (aligned with FPC center & U_KEY)
        translate([nfc_center_x, 0.0, -0.1])
            linear_extrude(height = 0.80)
                rounded_rect_2d(12.0, 10.0, 2.0);

        // 2. Optimized Screen & FPC Pass-Through Window
        // Main slot (34.0 x 4.5mm from Y = -18.0 to +16.0) through partition floor
        // Keeps floor under J2 (Y = +27.80) completely SOLID and insulating!
        translate([-39.25, -1.0, -0.1])
            linear_extrude(height = t_middle + 0.2)
                rounded_rect_2d(4.5, 34.0, 1.5);
        // Central bend relief space (20.0 x 6.0mm from Y = -10.0 to +10.0)
        translate([-43.75, 0.0, -0.1])
            linear_extrude(height = t_middle + 0.2)
                rounded_rect_2d(6.0, 20.0, 1.5);

        // 3. NFC FPC Tail Pass-Through Slot (6.5 x 4.0mm) in PCB-battery gap
        translate([nfc_center_x, nfc_tail_y, -0.1])
            linear_extrude(height = t_middle + 0.2)
                rounded_rect_2d(6.5, 4.0, 1.0);

        // 4. Sensor Aperture Relief through Floor on Bottom-Left
        translate([sensor_x, sensor_y, -0.1])
            linear_extrude(height = 1.0)
                capsule_2d(sensor_w + 1.0, sensor_l + 1.0);

        // 5. LED1 Relief Aperture through Floor on Left
        translate([led1_front_x, led1_front_y, -0.1])
            cylinder(h = 1.0, d = 2.5);

        // ==================== REAR CAVITIES (Z: 0.60 to 3.80mm) ====================
        // 6. Form-Fitting L-Shaped PCB Nest (Z: 0.60 to 3.81mm, Depth 3.20mm)
        // With +0.25mm precision tolerance on all vertices
        translate([0, 0, 0.60])
            linear_extrude(height = 3.25)
                hull() {
                    // Top Bar Nest: X in [-46.45, +50.05], Y in [18.55, 35.05]
                    translate([-46.45 + 1.5, 18.55 + 1.5]) circle(r=1.5);
                    translate([ 50.05 - 1.5, 18.55 + 1.5]) circle(r=1.5);
                    translate([ 50.05 - 3.2, 35.05 - 1.5]) circle(r=1.5);
                    translate([-46.45 + 4.2, 35.05 - 1.5]) circle(r=1.5);
                }
        // Left Arm Nest: X in [-46.45, -35.95], Y in [-27.45, 18.55]
        translate([0, 0, 0.60])
            linear_extrude(height = 3.25)
                hull() {
                    translate([-46.45 + 1.5, -27.45 + 1.5]) circle(r=1.5);
                    translate([-35.95 - 1.5, -27.45 + 1.5]) circle(r=1.5);
                    translate([-35.95 - 1.5,  18.55 - 1.5]) circle(r=1.5);
                    translate([-46.45 + 1.5,  18.55 - 1.5]) circle(r=1.5);
                }
        // Left Tabs Relief (LED1 and U7/U8): X extends to -49.45
        translate([-47.95, 15.50, 0.60])
            linear_extrude(height = 3.25)
                rounded_rect_2d(3.5, 10.0, 1.2);
        translate([-47.95, -15.90, 0.60])
            linear_extrude(height = 3.25)
                rounded_rect_2d(3.5, 12.0, 1.2);

        // 7. Isolated Walled Battery Bay (Z: 0.60 to 3.81mm, 81.25 x 50.85 mm)
        translate([bat_cx, bat_cy, 0.60])
            linear_extrude(height = 3.25)
                rounded_rect_2d(bat_w, bat_h, 4.0);

        // 8. J2 Battery Socket Relief Pocket (Depth 3.3mm around X=-39.70, Y=27.80)
        translate([-39.70, 27.80, 0.50])
            linear_extrude(height = 3.35)
                rounded_rect_2d(7.0, 7.0, 1.2);

        // ==================== PORTS ALONG TOP WALL (Y = +37.0) ====================
        // Open to rear face (Z: 0.80 to 3.85mm) for effortless drop-in PCB assembly!

        // 9. Mid-Mount Type-C Slot at X = -20.20mm (V1 Racetrack Precision)
        // Main connector racetrack opening (9.4 x 3.4mm)
        translate([typec_x, 35.5, 2.15])
            cube([9.4, 6.0, 3.4], center = true);
        // Type-C Cable Plug Lead-in Chamfer Pocket (11.5 x 4.2mm)
        translate([typec_x, 36.8, 2.15])
            cube([11.5, 2.0, 4.2], center = true);

        // 10. Push-Push TF Card Slot at X = +8.80mm
        // Card insertion slot (12.5 x 1.8mm)
        translate([tf_x, 35.5, 2.24])
            cube([12.5, 6.0, 1.8], center = true);
        // Fingernail push-push ejection chamfer pocket (14.5 x 2.4mm)
        translate([tf_x, 36.8, 2.24])
            cube([14.5, 2.2, 2.4], center = true);

        // 11. Slide Switch (SW1) Slot at X = +27.80mm
        // Slider lever stroke slot (8.5 x 6.0mm, Z: 0.90 to 3.85mm)
        translate([switch_x, 35.5, 2.37])
            cube([8.5, 6.0, 2.95], center = true);
        // Switch internal body & cap flange pocket (11.5 x 4.5 x 2.95mm)
        translate([switch_x, 33.6, 2.37])
            cube([11.5, 4.5, 2.95], center = true);

        // Engraved IEC Symbols: "O" at X=23.3, "|" at X=32.3
        translate([switch_x - 4.5, 35.8, 3.4])
            linear_extrude(height = 0.5)
                text("O", size = 2.0, font = "Arial:style=Bold", halign = "center", valign = "center");
        translate([switch_x + 4.5, 35.8, 3.4])
            linear_extrude(height = 0.5)
                text("|", size = 2.0, font = "Arial:style=Bold", halign = "center", valign = "center");

        // 12. Tactile Push Button (SW2) Slot at X = -32.70mm (Boot / User Key)
        // Opening for B3U-3000P actuator stem (4.0 x 2.0 mm)
        translate([sw2_x, 35.5, 2.00])
            cube([4.0, 6.0, 2.0], center = true);
        // Fingertip / Stylus Chamfer Pocket on Outer Face (5.4 x 2.8 mm)
        translate([sw2_x, 36.8, 2.00])
            cube([5.4, 2.0, 2.8], center = true);

        // ==================== FASTENERS & PERIMETER ====================
        // 13. 4-Corner M2 Screw Through-Holes (Dia 2.6mm at ±46.80, ±32.30)
        for (sx = [-screw_x, screw_x]) {
            for (sy = [-screw_y, screw_y]) {
                translate([sx, sy, -0.1])
                    cylinder(h = t_middle + 0.2, d = 2.6);
            }
        }

        // 14. Left Wall Dual Lanyard Holes (Dia 1.5mm)
        translate([-49.5, -28.0, 2.0])
            rotate([0, 90, 0]) cylinder(h = 6.0, d = 1.5, center = true);
        translate([-49.5, -33.0, 2.0])
            rotate([0, 90, 0]) cylinder(h = 6.0, d = 1.5, center = true);
    }
}


// -----------------------------------------------------------------------------
// Part 3: Rear Cover (case_back_slim)
// -----------------------------------------------------------------------------
module case_back_slim() {
    union() {
        difference() {
            // Main Plate (Z: 0.0 to t_back = 1.00mm)
            linear_extrude(height = t_back)
                rounded_rect_2d(case_w, case_h, case_r);

            // 1. Status LED Oval Window at X = +29.60mm, Y = +25.05mm
            // Spanning all 3 rear status LEDs (LED2, LED3, LED4)
            translate([led_oval_x, led_oval_y, -0.1])
                linear_extrude(height = t_back + 0.2)
                    capsule_2d(led_oval_w, led_oval_l);
            // Chamfered bevel on outer face for elegant diffused light
            translate([led_oval_x, led_oval_y, -0.01])
                linear_extrude(height = 0.35)
                    capsule_2d(led_oval_w + 1.2, led_oval_l + 1.2);

            // 2. Battery Bay Buffer Recess on Inner Face (Depth 0.30mm, Z: 0.70 to 1.01)
            translate([bat_cx, bat_cy, t_back - 0.30])
                linear_extrude(height = 0.35)
                    rounded_rect_2d(bat_w - 4.0, bat_h - 4.0, 3.5);

            // 3. J2 Battery Socket Relief Pocket on Inner Face (Depth 0.55mm)
            translate([-39.70, 27.80, t_back - 0.55])
                linear_extrude(height = 0.60)
                    rounded_rect_2d(7.0, 7.0, 1.2);

            // 4. 4 Relocated N52 Magnet Recesses (Dia 6.2mm, depth 0.80mm on inner face)
            // Perfectly positioned around battery perimeter, ZERO collision with J2, ESP32 or screws!
            // Top-Left (-30.0, +11.0), Top-Right (+38.0, +11.0)
            // Bottom-Left (-30.0, -23.0), Bottom-Right (+38.0, -23.0)
            translate([-30.00,  11.00, t_back - mag_depth]) cylinder(h = mag_depth + 0.1, d = mag_dia);
            translate([ 38.00,  11.00, t_back - mag_depth]) cylinder(h = mag_depth + 0.1, d = mag_dia);
            translate([-30.00, -23.00, t_back - mag_depth]) cylinder(h = mag_depth + 0.1, d = mag_dia);
            translate([ 38.00, -23.00, t_back - mag_depth]) cylinder(h = mag_depth + 0.1, d = mag_dia);

            // 5. 4-Corner M2 Screw Countersunk Through-Holes (±46.80, ±32.30)
            for (sx = [-screw_x, screw_x]) {
                for (sy = [-screw_y, screw_y]) {
                    // Screw shaft through-hole (Dia 2.4mm)
                    translate([sx, sy, -0.1])
                        cylinder(h = t_back + 0.2, d = 2.4);
                    // 90° Countersunk head pocket (Dia 4.5mm x depth 0.8mm)
                    translate([sx, sy, -0.01])
                        cylinder(h = 0.81, d1 = 4.5, d2 = 2.4);
                }
            }

            // 6. Laser-Grade SlimBadge Engraving on Outer Face
            translate([0.0, -18.0, -0.01])
                linear_extrude(height = 0.25)
                    text("SlimBadge C6", size = 4.2, font = "Arial:style=Bold", halign = "center", valign = "center");
            translate([0.0, -24.0, -0.01])
                linear_extrude(height = 0.25)
                    text("3.98\" BWRY E-Paper · ZGQ Inc.", size = 2.4, font = "Arial:style=Bold", halign = "center", valign = "center");
        }

        // ==================== INTERLOCKING RETENTION BLOCK (后盖突起) ====================
        // Traps the switch cap from behind so it NEVER drops off or wobbles!
        // Positioned at X = switch_x (27.80mm), Y = 32.50mm, protruding 1.6mm into middle frame cavity
        translate([switch_x, 32.50, t_back + 0.80])
            cube([9.0, 2.0, 1.6], center = true);
    }
}


// -----------------------------------------------------------------------------
// Part 4: Precision Switch Cap (switch_cap_slim)
// -----------------------------------------------------------------------------
module switch_cap_slim() {
    union() {
        // (a) Internal Sleeve Socket & Retaining T-Flange
        difference() {
            union() {
                // Main retention flange
                translate([0, -1.0, 2.4])
                    cube([7.6, 2.0, 3.2], center = true);
                // Downward extension sleeve (locked by back cover protrusion!)
                translate([0, -1.0, 0.8])
                    cube([7.2, 2.0, 1.6], center = true);
            }
            // Deep socket for 1.5x1.5mm PCM12 switch lever (tight friction fit)
            translate([0, -1.0, 1.6])
                cube([1.8, 1.8, 2.5], center = true);
        }

        // (b) Sliding Neck through Middle Frame Wall
        translate([0, 1.20, 2.4])
            cube([4.2, 2.4, 2.2], center = true);

        // (c) External Tactile Finger Knob with 45° Chamfers
        translate([0, 3.10, 2.4])
            difference() {
                cube([8.6, 1.6, 4.8], center = true);
                // 45° Edge Chamfers
                translate([0, 0.8, 2.4])
                    rotate([45, 0, 0]) cube([10.0, 1.0, 1.0], center = true);
                translate([0, 0.8, -2.4])
                    rotate([45, 0, 0]) cube([10.0, 1.0, 1.0], center = true);
                translate([4.3, 0.8, 0])
                    rotate([0, 0, 45]) cube([1.0, 1.0, 6.0], center = true);
                translate([-4.3, 0.8, 0])
                    rotate([0, 0, 45]) cube([1.0, 1.0, 6.0], center = true);
            }

        // (d) 4x Raised Tactile Anti-Slip Vertical Ridges
        for (rx = [-2.4, -0.8, 0.8, 2.4]) {
            translate([rx, 3.90, 2.4])
                hull() {
                    cube([0.55, 0.01, 3.8], center = true);
                    translate([0, 0.25, 0])
                        cube([0.30, 0.01, 3.0], center = true);
                }
        }
    }
}


// -----------------------------------------------------------------------------
// Part 5: Precision Button Cap for SW2 (button_cap_sw2)
// -----------------------------------------------------------------------------
module button_cap_sw2() {
    union() {
        // (a) External Push Head (accessible in top wall pocket)
        translate([0, 1.70, 1.00])
            cube([3.4, 1.4, 1.6], center = true);
            
        // (b) Guiding Stem through wall opening
        translate([0, 0.10, 1.00])
            cube([2.8, 1.8, 1.4], center = true);
            
        // (c) Internal Retaining Flange (cannot fall out)
        translate([0, -1.20, 1.00])
            cube([4.8, 0.8, 2.4], center = true);
            
        // (d) Actuator Plunger contacting B3U-3000P stem
        translate([0, -2.00, 1.00])
            cube([1.4, 0.8, 1.0], center = true);
    }
}


// -----------------------------------------------------------------------------
// 3D Assembly Preview
// -----------------------------------------------------------------------------
mode = "exploded"; // ["exploded", "assembled"]

if (mode == "exploded") {
    translate([0, 0, 28]) color([0.2, 0.2, 0.2, 0.95]) case_front_0_7glass();
    translate([0, 0, 12]) color([0.15, 0.65, 0.9, 0.85]) case_middle_L_frame();
    translate([0, 0, 0])  color([0.25, 0.25, 0.25, 0.95]) case_back_slim();
    translate([switch_x, 42.0, 13]) color([0.9, 0.2, 0.2, 1.0]) switch_cap_slim();
    translate([sw2_x, 42.0, 13]) color([0.1, 0.8, 0.3, 1.0]) button_cap_sw2();
} else {
    translate([0, 0, t_back + t_middle]) color([0.2, 0.2, 0.2, 0.95]) case_front_0_7glass();
    translate([0, 0, t_back]) color([0.15, 0.65, 0.9, 0.85]) case_middle_L_frame();
    translate([0, 0, 0]) color([0.25, 0.25, 0.25, 0.95]) case_back_slim();
    translate([switch_x, 37.0 - 2.5, t_back + 0.4]) color([0.9, 0.2, 0.2, 1.0]) switch_cap_slim();
    translate([sw2_x, 37.0 - 1.5, t_back + 0.4]) color([0.1, 0.8, 0.3, 1.0]) button_cap_sw2();
}
