# ภาพประกอบเกม (ใส่ภาพที่สร้างจาก GPT ไว้ในโฟลเดอร์นี้)

เกมจะใช้ภาพในโฟลเดอร์นี้อัตโนมัติถ้าชื่อไฟล์ตรงตามตาราง ถ้าไม่มีไฟล์ เกมจะใช้ภาพวาดชั่วคราวแทน ใส่ทีละไฟล์ได้ ไม่ต้องครบ

| ไฟล์ | ใช้ทำอะไร | ขนาด / รูปแบบ |
|---|---|---|
| `bg1.jpg` | ฉากด่าน 1 ป่าแห่งบทสนทนา (Part 1) | 1920×1080 JPG |
| `bg2.jpg` | ฉากด่าน 2 ทะเลพายุแห่งการอ่าน (Part 2) | 1920×1080 JPG |
| `bg3.jpg` | ฉากด่าน 3 ภูเขาไฟไวยากรณ์ (Part 3) | 1920×1080 JPG |
| `bg4.jpg` | ฉากสำรอง ปราสาทลอยฟ้า | 1920×1080 JPG |
| `boss1.png` … `boss4.png` | บอสประจำด่าน 1–4 | 1024×1024 PNG พื้นหลังโปร่งใส หันหน้าไปทางขวา |
| `class_warrior.png` | นักรบ (ดาบ) | 512×512 PNG โปร่งใส หันซ้าย |
| `class_mage.png` | จอมเวท (คทา ยิงลูกไฟ) | 〃 |
| `class_archer.png` | นักธนู | 〃 |
| `class_guardian.png` | ผู้พิทักษ์ (โล่) | 〃 |
| `class_sage.png` | นักปราชญ์ (หนังสือเวท ยิงแสง) | 〃 |
| `class_brawler.png` | นักสู้ค้อน | 〃 |

## เคล็ดลับสั่ง GPT
- ฉากหลัง: "wide fantasy game battle background, 16:9, [ป่าเรืองแสง/ทะเลพายุ/ภูเขาไฟ], left third open for a large boss, stone bridges across the middle-right, bottom third darker and simple, no characters, no text"
- บอส: "single fantasy boss monster, full body, facing right, transparent background, no text, game art" แล้วกำกับธีมด่าน เช่น slime king แห่งป่า, coral golem, lava dragon
- ตัวละคร: สั่งทั้ง 6 อาชีพในข้อความเดียวกันเพื่อให้สไตล์เหมือนกัน "chibi fantasy hero, full body, side view facing left, transparent background, feet at the bottom edge, same scale and art style" แล้วแยกบันทึกทีละตัว
- ให้เป็นสไตล์ของเราเอง ไม่ต้องอ้างอิงชื่อเกมหรือตัวละครที่มีอยู่แล้ว

## วิธีอัปโหลด
เปิด repo บน GitHub → เข้าโฟลเดอร์ `assets` → Add file → Upload files → ลากภาพลงไป → Commit changes รอ 1–2 นาทีแล้วรีเฟรชหน้าเกม
