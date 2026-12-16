# Effect sprites (ไม่บังคับ): ลูกไฟ พลัง รอยข่วน

ถ้าไม่มีไฟล์ เกมจะใช้เอฟเฟคที่วาดด้วยโค้ดเหมือนเดิม ถ้ามีไฟล์ เกมจะใช้รูปแทนเอง

## กติกาไฟล์
- วางในโฟลเดอร์ `assets/` ของ repo ตั้งชื่อตามตาราง (.png หรือ .webp)
- **พื้นหลังโปร่งใส** ภาพเดียวต่อไฟล์ ไม่ต้องทำหลายเฟรม (เกมหมุน ย่อขยาย และจางให้เอง)
- ของที่พุ่งได้ (ลูกไฟ กรด หนามน้ำแข็ง ขนนก ลูกศร ลูกพลัง) **ให้หัวชี้ไปทางขวา** หางอยู่ซ้าย
- ขนาดแนะนำ 256×128 สำหรับของที่พุ่ง, 256×256 สำหรับรอยข่วนและแสงกระแทก

| ไฟล์ | ใช้ตอนไหน |
|---|---|
| fx_fireball | อสูรปีก มังกร และนักเรียนสายไฟ |
| fx_acid | ก้อนกรดของสไลม์ |
| fx_puddle | แอ่งกรดบนพื้น (ภาพแบนกว้าง มองจากด้านข้าง) |
| fx_shard | หนามน้ำแข็งของโกเลม |
| fx_bubble | ฟองของปู |
| fx_feather | ขนนกของนกฮูก |
| fx_claw | รอยกรงเล็บ 3 เส้นของหมาป่า (แนวตั้งเฉียง) |
| fx_impact | แสงกระแทกตอนโดนตี |
| fx_orb | ลูกพลังแสงของนักเรียนสายเวท |
| fx_arrow | ลูกศรของนักเรียนสายธนู |

สายฟ้าของลิชและนกฮูกยังวาดด้วยโค้ด เพราะต้องลากเส้นจากบอสไปหาเป้าหมายแต่ละคน

## Prompt หลัก (ใช้ร่วมกับทุกชิ้น)
> 16-bit pixel art game effect sprite, single object, centered, transparent background, no text, no character, bright glowing colors with dark outline, crisp pixels, side view, [รายละเอียดชิ้น]

## รายละเอียดแต่ละชิ้น (วางแทน [รายละเอียดชิ้น])
- fx_fireball: a flaming fireball flying to the right, bright yellow-white core, orange and red flame trail streaming to the left, small embers
- fx_acid: a glob of toxic green acid flying to the right, glossy bubbles, dripping trail to the left
- fx_puddle: a flat puddle of bubbling toxic green acid on the ground, wide and short, seen from the side
- fx_shard: a sharp jagged ice crystal shard pointing to the right, pale blue and white, frosty sparkles
- fx_bubble: a single shiny water bubble with icy highlights, round, slightly translucent
- fx_feather: a glowing blue-white feather with tiny lightning sparks, pointing to the right
- fx_claw: three parallel diagonal claw slash marks, glowing toxic green edges with white core, vertical
- fx_impact: a hit spark burst, star-shaped explosion of white and yellow light, radial
- fx_orb: a ball of holy light energy, white core with pale gold glow, small sparkles, trail to the left
- fx_arrow: a wooden arrow with metal tip pointing right, faint golden motion streak
