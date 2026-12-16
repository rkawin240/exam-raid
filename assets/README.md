# ภาพประกอบ Exam Raid (สไตล์พิกเซล 16-bit น่ารัก)

เกมวาดภาพพิกเซลในตัวอยู่แล้ว ไม่ต้องใส่อะไรก็เล่นได้
ถ้าอยากได้ภาพสวยขึ้น ให้ GPT วาดแล้วอัปโหลดไฟล์ไว้ในโฟลเดอร์ `assets/` นี้ ชื่อไฟล์ต้องตรงตามตาราง เกมจะใช้ภาพนั้นแทนภาพในตัวทันที

| ไฟล์ | ใช้ทำอะไร | ขนาดแนะนำ |
|---|---|---|
| `bg1.jpg` | ฉากด่านป่า (Part 1) | 1920×1080 แนวนอน |
| `bg2.jpg` | ฉากด่านทะเล (Part 2) | 1920×1080 |
| `bg3.jpg` | ฉากด่านภูเขาไฟ (Part 3) | 1920×1080 |
| `bg4.jpg` | ฉากด่านท้องฟ้า (ด่านเสริม) | 1920×1080 |
| `boss1.png` | ราชาสไลม์แห่งป่า | 1024×1024 พื้นหลังโปร่งใส หันขวา |
| `boss2.png` | ราชาปูพายุ | 1024×1024 โปร่งใส หันขวา |
| `boss3.png` | มังกรลาวาจอมงอแง | 1024×1024 โปร่งใส หันขวา |
| `boss4.png` | นกฮูกสายฟ้า | 1024×1024 โปร่งใส หันขวา |
| `class_warrior.png` … | ตัวละครแต่ละอาชีพ (ไม่แนะนำ ดูหมายเหตุ) | 512×512 โปร่งใส หันซ้าย |

**หมายเหตุตัวละคร:** ตัวละครในเกมให้นักเรียนเลือกสีผม สีผิว สีชุดเองได้ ถ้าใส่ `class_*.png` ทุกคนในอาชีพนั้นจะหน้าตาเหมือนกันหมด จึงแนะนำให้ใช้ GPT วาดแค่ **ฉากกับบอส** ก็พอ

## ข้อความคุมสไตล์ (ใส่ต้นทุก prompt ให้ภาพเข้าชุดกัน)

```
Cute 16-bit pixel art in the style of classic SNES-era RPGs, chunky visible pixels,
limited soft pastel palette (about 24 colors), clean 1-pixel dark purple outline (#2b1d3c),
simple 2-tone cel shading, kawaii proportions, cheerful and friendly, no text, no logo,
no watermark, original design (not from any existing game).
```

## Prompt ฉาก (bg1–bg4)

ให้ฉากด้านซ้ายโล่งไว้ตั้งบอส ด้านขวาเว้นที่ให้ตัวละครยืน และครึ่งล่างไม่ต้องมีรายละเอียดมาก (กล่องคำถามจะทับ)

- **bg1 ป่า:** `[style] Wide 16:9 side-view background of a sunny enchanted forest clearing, big round trees, mushrooms, flowers, soft clouds, light blue sky, open grassy ground, left side empty for a boss, calm and simple lower third.`
- **bg2 ทะเล:** `[style] Wide 16:9 side-view background of a tropical beach at the edge of a stormy sea, sand, palm trees, rocks, waves, a few dark clouds with light rain, left side open, simple lower third.`
- **bg3 ภูเขาไฟ:** `[style] Wide 16:9 side-view background of a cute volcano land at dusk, orange-purple sky, glowing lava rivers in the distance, dark rocks, small embers floating, left side open, simple lower third.`
- **bg4 ท้องฟ้า:** `[style] Wide 16:9 side-view background of floating sky islands above the clouds, pastel sunset, small waterfalls, distant castle silhouette, left side open, simple lower third.`

## Prompt บอส (boss1–boss4)

ทุกตัว: `full body, facing right, centered, transparent background, single character only, chubby and cute but a little mischievous, big shiny eyes`

- **boss1 ราชาสไลม์แห่งป่า:** `[style] A giant green jelly slime king with a tiny golden crown, leaf cape, blushing cheeks, small vine scepter, [ทุกตัว]`
- **boss2 ราชาปูพายุ:** `[style] A big red crab king with one oversized claw, a seashell crown, little storm cloud floating above his head, [ทุกตัว]`
- **boss3 มังกรลาวาจอมงอแง:** `[style] A round baby lava dragon with tiny wings, glowing orange belly, puffing a small smoke cloud, grumpy pout, [ทุกตัว]`
- **boss4 นกฮูกสายฟ้า:** `[style] A fluffy purple thunder owl with huge round eyes, lightning-shaped feather tufts, tiny sparks around its wings, [ทุกตัว]`

**เคล็ดลับ**
- ถ้า GPT ทำพื้นหลังไม่โปร่งใส พิมพ์เพิ่มว่า `remove the background, export as transparent PNG`
- ถ้าภาพออกมาเนียนเกินไปไม่เป็นพิกเซล เพิ่ม `low resolution pixel art upscaled with nearest neighbor, pixels must be clearly visible`
- ถ้าบอสหันผิดด้าน ให้ขอ `flip horizontally so it faces right`
- ทำให้ครบทุกตัวในแชตเดียวกัน แล้วบอก GPT ว่า `use the exact same style as the previous image` ภาพจะเข้าชุดกัน

## วิธีอัปโหลด
1. เปิด https://github.com/rkawin240/exam-raid/tree/main/assets
2. กด **Add file → Upload files** ลากไฟล์ที่ตั้งชื่อถูกแล้วมาวาง แล้วกด **Commit changes**
3. รอ 1–2 นาที แล้วรีเฟรชหน้าเกม
