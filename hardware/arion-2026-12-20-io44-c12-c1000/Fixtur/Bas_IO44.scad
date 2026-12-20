// Underdel till IO44. Mått i mm. Sett från komponentsidan.
// H1 är hålet uppe till vänster. Montera fyra lösa isolerande M3-distanser.
$fn = 72;
thickness = 5;
clearance = 3.4;
difference() {
    cube([152,124,thickness]);
    for (x = [16,136], y = [32,92])
        translate([x,y,-1]) cylinder(h=thickness+2,d=clearance);
}
