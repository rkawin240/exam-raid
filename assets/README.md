# ภาพประกอบ Exam Raid (ฉากภาพวาดสวย + มอนสเตอร์พิกเซล)

เกมวาดฉากและบอสในตัวอยู่แล้ว ไม่ต้องใส่อะไรก็เล่นได้
ถ้าอยากได้ฉากสวยระดับเกม MMO 2D ให้ GPT วาดแล้วอัปโหลดไว้ในโฟลเดอร์ `assets/` นี้ ชื่อไฟล์ต้องตรงตามตาราง เกมจะใช้ภาพนั้นแทนทันที (รองรับ .webp, .png, .jpg ถ้ามีหลายนามสกุลเกมใช้ .webp ก่อน)

**ตอนนี้ใส่ภาพจาก GPT ครบแล้ว: ฉาก 4 ภาพ และบอส 8 ตัว (ไฟล์ .webp)** ถ้าจะเปลี่ยนภาพใหม่ ให้ลบไฟล์ .webp ชื่อเดียวกันออกก่อน หรือส่งภาพมาให้ผมแปลงให้

| ไฟล์ | ใช้ทำอะไร | ขนาดแนะนำ |
|---|---|---|
| `bg1.jpg` | ป่าเงาแห่งบทสนทนา (Part 1) | 1920×1080 แนวนอน |
| `bg2.jpg` | ถ้ำน้ำแข็งแห่งการอ่าน (Part 2) | 1920×1080 |
| `bg3.jpg` | ป้อมลาวาแห่งไวยากรณ์ (Part 3) | 1920×1080 |
| `bg4.jpg` | ซากวิหารพายุ (ด่านเสริม) | 1920×1080 |
| `boss1.png` | หมาป่าเงาพงไพร | 1024×1024 พื้นหลังโปร่งใส หันขวา |
| `boss2.png` | โกเลมน้ำแข็งโบราณ | 1024×1024 โปร่งใส หันขวา |
| `boss3.png` | อสูรปีกเพลิง | 1024×1024 โปร่งใส หันขวา |
| `boss4.png` | ลิชแห่งพายุ | 1024×1024 โปร่งใส หันขวา |
| `boss1b.png` | ราชาสไลม์หนองมรณะ (บอสคลาสสิก ด่าน 1) | 1024×1024 โปร่งใส หันขวา |
| `boss2b.png` | ปูเกราะน้ำแข็ง (ด่าน 2) | 1024×1024 โปร่งใส หันขวา |
| `boss3b.png` | มังกรลาวาโลกันตร์ (ด่าน 3) | 1024×1024 โปร่งใส หันขวา |
| `boss4b.png` | นกฮูกอสนีบาต (ด่าน 4) | 1024×1024 โปร่งใส หันขวา |

ตัวละครนักเรียนไม่ต้องทำ (นักเรียนแต่งสีเอง) ส่วนของตกแต่งตัวละครดูไฟล์ `สเปกชิ้นส่วนตกแต่ง.md`

## Prompt ฉาก (bg1–bg4)
ใส่ข้อความนี้ต้นทุก prompt ฉาก:
```
Beautiful hand-painted 2D side-scrolling fantasy MMORPG background, rich atmospheric lighting,
soft painterly brushwork, layered depth (foreground, midground, far background), slightly dark
and mysterious mood suitable for teenagers, 16:9, no characters, no text, no logo, no UI,
original design. Keep the left third fairly open (a boss stands there) and keep the lower
third simple and darker (a question panel covers it).
```
- **bg1:** `A misty dark forest at night, giant twisted ancient trees, glowing fireflies, moonlight shafts through the canopy, hanging vines, blue-green fog.`
- **bg2:** `A vast frozen ice cavern, huge glowing blue icicles hanging from the ceiling, crystal ice pillars, light beams from a crack above, snow floor, cold blue palette.`
- **bg3:** `A volcanic fortress, dark stone towers with glowing windows, rivers of lava, a smoking volcano in the distance, ember particles, red-orange palette.`
- **bg4:** `Ancient temple ruins during a thunderstorm, broken stone pillars and arches, floating rock fragments, lightning in dark clouds, rain, teal-grey palette.`

## Prompt บอส (boss1–boss4)
ใส่ต้นทุก prompt บอส:
```
Detailed 16-bit pixel art boss monster sprite, menacing and powerful but not gory, strong
silhouette, limited palette with dithering, dark 1-pixel outline, glowing eyes, full body,
facing right, centered, transparent background, single creature only, original design.
```
- **boss1 หมาป่าเงาพงไพร:** `A huge shadow wolf with thorny spikes along its back, glowing green eyes, dark purple fur, faint green runes on its shoulder.`
- **boss2 โกเลมน้ำแข็งโบราณ:** `An ancient stone golem covered in jagged blue ice crystals, glowing cyan core in its chest, massive fists.`
- **boss3 อสูรปีกเพลิง:** `A horned winged demon with a bone skull face, dark bat wings, glowing lava cracks on its body, sharp claws.`
- **boss4 ลิชแห่งพายุ:** `A hooded skeletal lich in a tattered indigo robe with gold trim, holding a staff topped with a crackling lightning orb.`
- **boss1b ราชาสไลม์หนองมรณะ:** `A huge toxic swamp slime with a rusted broken crown, three glowing yellow eyes, a jagged mouth full of teeth, bones sunk inside its dark green ooze.`
- **boss2b ปูเกราะน้ำแข็ง:** `A giant armored crab with an ice-crystal spiked shell, one oversized raised claw, glowing eyestalks, steel-blue carapace.`
- **boss3b มังกรลาวาโลกันตร์:** `A dark obsidian dragon with glowing lava cracks, curved horns, small wings, fire glowing in its open jaws.`
- **boss4b นกฮูกอสนีบาต:** `A giant storm owl with wings spread, glowing electric yellow eyes, sharp talons gripping a branch, lightning crackling on its wings.`

**เคล็ดลับ**
- ถ้าพื้นหลังบอสไม่โปร่งใส พิมพ์เพิ่ม `remove the background, export as transparent PNG`
- ถ้าบอสหันผิดด้าน ขอ `flip horizontally so it faces right`
- ทำทุกภาพในแชตเดียวกัน แล้วบอก `use the exact same style as the previous image` ภาพจะเข้าชุดกัน

## วิธีอัปโหลด
1. เปิด https://github.com/rkawin240/exam-raid/tree/main/assets
2. กด **Add file → Upload files** ลากไฟล์ที่ตั้งชื่อถูกแล้วมาวาง แล้วกด **Commit changes**
3. รอ 1–2 นาที แล้วรีเฟรชหน้าเกม

## Whole-body heroes (students pick on the HERO tab)
`assets/hero_<class>_<n>.webp|png`, class = warrior, mage, archer, guardian, sage, brawler; n = 1,2,3… with no gaps.
One character per file, full body, facing LEFT, transparent or flat single-colour background (the game removes it, trims and scales).
GPT prompt: project file parts/prompt_GPT_ฮีโร่ทั้งตัว.md
