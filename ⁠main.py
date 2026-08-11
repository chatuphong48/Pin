import  cadquery as cq

# 1. สร้างฐาน 100 x 100 x 3 mm
base = cq.Workplane("XY").box(100, 100, 3)

# 2. สร้าง Pin หกเหลี่ยม ขอบยาว 20 mm (diameter=40) สูง 105 mm
pin = (
    cq.Workplane("XY")
    .workplane(offset=1.5)
    .polygon(nSides=6, diameter=40)
    .extrude(105)
)

# 3. รวมชิ้นงาน
model = base.union(pin)

# 4. ส่งออกไฟล์ STEP
cq.exporters.export(model, "Pin_Fin_Hexagon.step")
print("STEP file generated successfully!")
