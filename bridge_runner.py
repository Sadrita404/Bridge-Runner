from pathlib import Path
from math import sqrt
import argparse
import cadquery as cq

ROOT = Path(__file__).resolve().parent
BLUE = (0.09, 0.33, 0.79)
DARK = (0.12, 0.14, 0.17)
METAL = (0.61, 0.63, 0.65)
GUARD_INNER = 81.5
GUARD_OUTER = 84.3
GUARD_HEIGHT = 33
INLET_RADIUS = 2.2
INLET_OUTER_FLARE = 1.85
PROP_DIAMETER = 152.4
SPIDER_Z = 112
DECK_Z = 87
FC_Z = 61
BAT_Z = 24
FRAME_TRAVEL = 35
MOTOR_MOUNT_Z = SPIDER_Z + 5
VANE_Z = 100
ARCH_X = 54
ARCH_HOLES = tuple((x, y) for x in (-54, 54) for y in (-54, 54))
CORE_HOLES = tuple((x, y) for x in (-29, 29) for y in (-29, 29))
SPACER_TIERS = (("lower",BAT_Z,FC_Z-5), ("middle",FC_Z,DECK_Z-5), ("upper",DECK_Z,SPIDER_Z))
SERVO_LUGS = (-9.8, 21.0)
VANE_ANGLES = (0, 90, 180, 270)
DIRECTIONS = ("front", "right", "rear", "left")


def box(x, y, z, at):
    return cq.Workplane("XY", origin=at).box(x, y, z).val()


def cylinder(r, h, at, axis=(0, 0, 1)):
    return cq.Solid.makeCylinder(r, h, cq.Vector(*at), cq.Vector(*axis))


def slab(points, thick, z):
    return cq.Workplane("XY", origin=(0, 0, z)).polyline(points).close().extrude(thick).val()


def z_bore(body, points, radius, bottom, height):
    return body.cut(*(cylinder(radius, height, (x, y, bottom)) for x, y in points))


def orient(shape, angle):
    return shape.rotate((0, 0, 0), (0, 0, 1), angle)


def guard_ring():
    top = SPIDER_Z + GUARD_HEIGHT
    tangent = top - INLET_RADIUS
    lip = GUARD_INNER + INLET_RADIUS
    section = (
        cq.Workplane("XZ")
        .moveTo(GUARD_OUTER, top - 4)
        .spline(
            [(GUARD_OUTER + INLET_OUTER_FLARE / 2, top - 2),
             (GUARD_OUTER + INLET_OUTER_FLARE, top)],
            tangents=[(0, 1), (0, 1)], includeCurrent=True,
        )
        .lineTo(lip, top)
        .threePointArc(
            (lip - INLET_RADIUS / sqrt(2), tangent + INLET_RADIUS / sqrt(2)),
            (GUARD_INNER, tangent),
        )
        .lineTo(GUARD_INNER, SPIDER_Z)
        .lineTo(GUARD_OUTER, SPIDER_Z)
        .close()
    )
    return section.revolve().val()


def rotor_spoke():
    edge = [(10, 5), (24, 4), (33, 3.1), (41, 4), (49, 3.1),
            (68, 3.1), (76.4, 4.7), (81, 5), (84.1, 5)]
    outline = [(r, -half) for r, half in edge] + list(reversed(edge))
    arm = slab(outline, 5, SPIDER_Z)
    return cq.Workplane(obj=arm).faces(">Z").edges().chamfer(0.85).val()


def crown():
    ring = guard_ring()
    plate = cylinder(16.5, 5, (0, 0, SPIDER_Z))
    bridge = rotor_spoke()
    arms = [orient(bridge, angle + 45) for angle in VANE_ANGLES]
    pads = [cylinder(5.2, 5, (x, y, SPIDER_Z)) for x, y in (*ARCH_HOLES, *CORE_HOLES)]
    body = ring.fuse(plate, *arms, *pads).clean()
    body = z_bore(body, ARCH_HOLES + CORE_HOLES, 1.65, SPIDER_Z, 6)
    motor_holes = [(x, y) for x in (-9.5, 9.5) for y in (-9.5, 9.5)]
    body = z_bore(body, motor_holes, 1.65, SPIDER_Z, 6)
    return z_bore(body, [(0,0)], 4.5, SPIDER_Z, 6).clean()


def arch(side):
    outline = [(94,0),(98,1.8),(98,4),(81,4),(78,6),(72,29),(67,52),
               (64,73),(63,93),(63,112),(44,112),(30,126),(-30,126),
               (-44,112),(-63,112),(-63,93),(-64,73),
               (-67,52),(-72,29),(-78,6),(-81,4),(-98,4),(-98,1.8),(-94,0),
               (-73,0),(-69,3),(-62,29),(-57,53),(-54,75),(-53,93),
               (-51,99),(-44,103),(-30,117),(30,117),(44,103),(51,99),(53,93),(54,75),
               (57,53),(62,29),(69,3),(73,0)]
    runner = cq.Workplane("YZ", origin=(side*ARCH_X-3.3, 0, 0)).polyline(
        outline).close().extrude(6.6).val()
    outer = side * (ARCH_X + 3.3)
    inner = outer - side * 15
    foot = slab([(outer,-98),(inner+side*2,-98),(inner,-95),(inner,95),
                 (inner+side*2,98),(outer,98)],3.6,0)
    tabs = [box(9.6,11,6,(outer-side*4.8,y,109)) for y in (-54,54)]
    body = runner.fuse(foot,*tabs).clean()
    return z_bore(body, [(side*ARCH_X,y) for y in (-54,54)], 1.65, 102, 10).clean()


def column_spacer(x, y, bottom, top):
    outer = cylinder(3.8,top-bottom,(x,y,bottom))
    return outer.cut(cylinder(1.65,top-bottom,(x,y,bottom))).clean()


def platform(z, length, width=68):
    plate = box(width,length,5,(0,0,z-2.5))
    return z_bore(plate, CORE_HOLES, 1.65, z-5, 5)


def shelf_window(width, length, x, y, z):
    tool = box(width, length, 7, (x, y, z - 2.5))
    return cq.Workplane(obj=tool).edges("|Z").fillet(3).val()


def battery_tray():
    body = platform(BAT_Z,94)
    for y in (-12,12):
        for side in (-1,1):
            groove = box(3.1,21.4,7,(side*21.8,y,BAT_Z-2.5))
            body = body.cut(groove)
    for y in (-20,20):
        body = body.cut(box(35,3.6,1.3,(0,y,BAT_Z-0.65)))
        for x in (-16.8,16.8):
            body = body.cut(box(2.7,3.6,5,(x,y,BAT_Z-2.5)))
    body = body.cut(*(shelf_window(34, 15, 0, y, BAT_Z) for y in (-33, 33)))
    stop = box(39,3.5,4,(0,44,BAT_Z+2))
    return body.fuse(stop).clean()


def electronics_shelf():
    body = platform(FC_Z,68)
    for y in (-25,25):
        for x in (-11.8,11.8):
            body = body.cut(box(8,6,5,(x,y,FC_Z-2.5)))
    body = body.cut(*(shelf_window(12, 43, x, 0, FC_Z) for x in (-24, 24)))
    return body.cut(box(8,23,5,(0,0,FC_Z-2.5))).clean()


def servo_shelf():
    body = platform(DECK_Z,68,68)
    fences = []
    tools = []
    for a in VANE_ANGLES:
        for x in SERVO_LUGS:
            fence = box(6.6,4.0,18.9,(x,-32,DECK_Z+9.35))
            hole = cq.Workplane("XZ", origin=(x,-29.5,VANE_Z)).polyline(
                [(-1.9,-1.5),(1.9,-1.5),(1.9,1.2),(0,3.1),(-1.9,1.2)]
            ).close().extrude(5).val()
            tools.append(orient(hole,a))
            fences.append(orient(fence,a))
    body = body.fuse(*fences).clean()
    service = box(24,24,5,(0,0,DECK_Z-2.5))
    return body.cut(service,*tools).clean()


def vane(angle, deflection=0):
    profile = [(-39,103),(-44,105),(-69,102),(-73,99),(-72,51),
               (-68,48),(-43,51),(-40,54),(-40,80),(-39,84)]
    foil = cq.Workplane("YZ", origin=(-4.5,0,0)).polyline(profile).close().extrude(2.2).val()
    perimeter = [e for e in foil.Edges() if e.BoundingBox().xlen < 1e-6]
    foil = foil.fillet(0.5, perimeter)
    foil = foil.translate((0,0,VANE_Z-91))
    pad = box(9.0,4,27,(0,-39.5,VANE_Z))
    body = foil.fuse(pad).clean()
    relief = cylinder(2.1,5,(0,-42,VANE_Z),(0,1,0))
    body = body.cut(relief).clean()
    moved = body.rotate((0,0,VANE_Z), (0,1,VANE_Z), deflection)
    return orient(moved,angle)


def propeller():
    hub = cylinder(6.6, 6.4, (0,0,136.5)).cut(cylinder(2.5,6.4,(0,0,136.5)))
    blade = slab([(4,-4),(18,-7),(50,-6.6),(69,-4.5),(75.6,-2.4),
                  (76.2,0),(72,1.9),(52,3.4),(27,6.2),(7,5)], 2.1, 138.65)
    return hub.fuse(blade, orient(blade,180)).clean()


def servo(angle):
    case = box(23.6,24.0,11.6,(5.7,-22.1,VANE_Z))
    tabs = [box(7.5,2.1,9.0,(x,-28.9,VANE_Z)) for x in (-9.2,20.2)]
    return orient(case.fuse(*tabs).clean(),angle)


def horn(angle):
    shaft = cylinder(2.8,2.4,(0,-34.0,VANE_Z),(0,-1,0))
    arm = box(5.8,1.1,22,(0,-36.95,VANE_Z))
    return orient(shaft.fuse(arm).clean(),angle)


def screw(x, y, top, length=16):
    shank = cylinder(1.5,length,(x,y,top-length))
    head = cylinder(2.75,3,(x,y,top))
    return shank.fuse(head).clean()


def nut(x, y, bottom):
    hexagon = cq.Workplane("XY", origin=(x,y,bottom)).polygon(6,6.35).extrude(4).val()
    return hexagon.cut(cylinder(1.5,4,(x,y,bottom))).clean()


def power_connector(at):
    return box(15.65,24.0,8.3,at)


def harness(points, diam):
    pieces = []
    for start,end in zip(points,points[1:]):
        a,b = cq.Vector(*start),cq.Vector(*end)
        v = b-a
        pieces.append(cylinder(diam/2,v.Length,start,v.toTuple()))
    for at in points[1:-1]:
        pieces.append(cq.Solid.makeSphere(diam/2,cq.Vector(*at),angleDegrees1=-90,angleDegrees2=90))
    return pieces[0].fuse(*pieces[1:]).clean()


def flight_battery():
    return box(39,82,24,(0,0,BAT_Z+12))


def battery_strap(y):
    width = 20
    side_bands = [box(1,width,30.5,(x,y,BAT_Z+9)) for x in (-21.6,21.6)]
    return box(44.2,width,1,(0,y,BAT_Z+24.5)).fuse(
        box(44.2,width,1,(0,y,BAT_Z-5.5)), *side_bands).clean()


def built_parts(detail=True):
    parts = [
        ("PRINT_Rotor crown", crown(), BLUE),
        ("PRINT_Left arch and skid", arch(-1), BLUE),
        ("PRINT_Right arch and skid", arch(1), BLUE),
        *[(f"PRINT_{tier.capitalize()} column spacer {i+1}",column_spacer(x,y,bottom,top),BLUE)
          for tier,bottom,top in SPACER_TIERS for i,(x,y) in enumerate(CORE_HOLES)],
        ("PRINT_Battery tray", battery_tray(), BLUE),
        ("PRINT_Electronics shelf", electronics_shelf(), BLUE),
        ("PRINT_Servo shelf", servo_shelf(), BLUE),
        ("PURCHASE_Lift motor", cylinder(17.4,18.8,(0,0,MOTOR_MOUNT_Z)).fuse(
            cylinder(2.5,16.1,(0,0,MOTOR_MOUNT_Z+18.8))).clean(), DARK),
        ("PURCHASE_6 inch rotor", propeller(), DARK),
        ("REFERENCE_Motor kit M5 prop locknut", cq.Workplane("XY",origin=(0,0,142.9)).polygon(
            6, 8.9).circle(2.5).extrude(5).val(), METAL),
        ("PURCHASE_Flight battery", flight_battery(), (0.19,0.24,0.40)),
        ("PURCHASE_Flight controller", cq.Compound.makeCompound([
            box(32,52,1.6,(0,0,FC_Z+3)), box(32,49,1.6,(0,-1.5,FC_Z+13.5)),
            box(29,21,1.4,(0,10,FC_Z+18.7)), box(8,18,6,(9,-13,FC_Z+8)),
            box(28,8,8,(0,18,FC_Z+6.6))]), DARK),
        ("PURCHASE_60 A ESC", box(30,73,12,(0,0,BAT_Z-13)), DARK),
        ("PURCHASE_RC receiver", box(13,11,3,(-13,-10,DECK_Z-7)), (0.13,0.26,0.23)),
        ("PURCHASE_XT60 plug", power_connector((-27,57,43)), (0.87,0.55,0.1)),
        ("PURCHASE_Battery strap front", battery_strap(-12), DARK),
        ("PURCHASE_Battery strap rear", battery_strap(12), DARK),
        *[(f"PRINT_{name.capitalize()} vane", vane(angle), BLUE)
          for name,angle in zip(DIRECTIONS,VANE_ANGLES)],
        *[(f"PURCHASE_{name.capitalize()} servo", servo(angle), DARK)
          for name,angle in zip(DIRECTIONS,VANE_ANGLES)],
        *[(f"REFERENCE_{name.capitalize()} stock horn", horn(angle), METAL)
          for name,angle in zip(DIRECTIONS,VANE_ANGLES)],
        *[(f"PURCHASE_Motor screw {i+1}", screw(x,y,SPIDER_Z,8).rotate(
            (x,y,SPIDER_Z),(x+1,y,SPIDER_Z),180),METAL)
          for i,(x,y) in enumerate(((-9.5,-9.5),(-9.5,9.5),(9.5,-9.5),(9.5,9.5)))],
    ]
    for i,(x,y) in enumerate(ARCH_HOLES):
        parts.append((f"PURCHASE_M3 skid screw {i+1}",screw(x,y,SPIDER_Z+5),METAL))
        parts.append((f"PURCHASE_M3 skid locknut {i+1}",nut(x,y,SPIDER_Z-10),METAL))
    for i,(x,y) in enumerate(CORE_HOLES):
        parts.append((f"PURCHASE_M3 column stud {i+1}",cylinder(1.5,110,(x,y,12)),METAL))
        parts.append((f"PURCHASE_M3 column lower locknut {i+1}",nut(x,y,BAT_Z-9),METAL))
        parts.append((f"PURCHASE_M3 column upper locknut {i+1}",nut(x,y,SPIDER_Z+5),METAL))
    if detail:
        for i in range(3):
            d = (i - 1) * 3.0
            parts.append((f"REFERENCE_Motor phase lead {i+1}",
                          harness(((13,11+d,120),(26,18+d,120),(38,32+d,114),
                                   (39,39+d,87),(37,42+d,30),(21,45+d,16),(11,37+d,11)),2.4),DARK))
        for label, color, d in (("positive",(0.76,0.10,0.09),2.4),("negative",DARK,-2.4)):
            parts.append((f"REFERENCE_Battery {label} lead",
                          harness(((d,41,39),(d,58,40),(-14,69,42),
                                   (-27+d,69,43)),3.8),color))
            parts.append((f"REFERENCE_Input {label} lead",
                          harness(((-27+d,45,43),(-37+d,41,45),
                                   (-36+d,15,63),(-20+d,13,66)),3.8),color))
            parts.append((f"REFERENCE_ESC {label} lead",
                          harness(((d,-36.5,11),(d,-47,13),(-9+d,-53,21),
                                   (-14+d,-48,52),(-13+d,-25,62)),3.2),color))
        for i,(name,a) in enumerate(zip(DIRECTIONS,VANE_ANGLES)):
            route = harness(((11,-11,VANE_Z),(10,-7,VANE_Z-2),(8,-4,DECK_Z),
                             (8,-5,DECK_Z-7),(8,-12,78),(8,-14,76)),2.0)
            parts.append((f"REFERENCE_{name.capitalize()} servo cable",
                          orient(route,a),DARK))
        parts.append(("REFERENCE_Receiver cable",harness(
            ((-13,-5,80),(-17,0,78),(-17,4,74),(-16,7,72)),1.6),DARK))
        parts.append(("REFERENCE_ESC signal cable",harness(
            ((7,-36,13),(14,-48,15),(23,-50,16),(25,-49,25),(23.5,-43,35),
             (23.2,-30,43),(24,-17,53),(24,-17,66),(21,-17,78),(9,-21,78)),2.1),DARK))
    return parts


def write_assembly(parts):
    assembly = cq.Assembly(name="Bridge Runner")
    for name, body, color in parts:
        assembly.add(body, name=name, color=cq.Color(*color))
    assembly.export(str(ROOT / "Bridge Runner.step"))
    return assembly


def print_pose(name, body):
    if "Left arch" in name or "vane" in name:
        body = body.rotate((0,0,0),(0,1,0),-90)
    elif "Right arch" in name:
        body = body.rotate((0,0,0),(0,1,0),90)
    b = body.BoundingBox()
    return body.translate((-b.center.x,-b.center.y,-b.zmin))


def export_print(parts):
    directory = ROOT / "print"
    directory.mkdir(exist_ok=True)
    names = set()
    for name, body, _ in parts:
        if not name.startswith("PRINT_"):
            continue
        if "vane" in name:
            if "Front" not in name:
                continue
            name, body = "PRINT_Control_vane", vane(0)
        if "column spacer" in name:
            if not name.endswith(" 1"):
                continue
            name = name[:-2]
        path = directory / (name.replace(" ","_")+".stl")
        assert name not in names
        names.add(name)
        print_pose(name, body).exportStl(str(path),tolerance=0.045,angularTolerance=0.09)


def main():
    arg = argparse.ArgumentParser()
    arg.add_argument("--assembly-only",action="store_true")
    options = arg.parse_args()
    parts = built_parts()
    for name, body, _ in parts:
        assert body.isValid(), name
        if name.startswith("PRINT_"):
            assert len(body.Solids()) == 1, name
    write_assembly(parts)
    if not options.assembly_only:
        export_print(parts)


if __name__ == "__main__":
    main()