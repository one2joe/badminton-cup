# 🏸 BNI Friendship Badminton Cup 2027

คลังเอกสาร โปสเตอร์ และเว็บแอปตารางคะแนนสดสำหรับการจัดการแข่งขันแบดมินตันเชื่อมสัมพันธ์ระหว่างแชพเตอร์ในโซนภาคเหนือตอนบน (**เชียงใหม่ ลำพูน ลำปาง และเชียงราย**)

- **วันแข่งขัน:** วันเสาร์ที่ 20 กุมภาพันธ์ 2570 (ลงทะเบียน 08.30 น. | แข่งขัน 09.00–18.00 น.)
- **สถานที่:** สนาม On Court Badminton จังหวัดเชียงใหม่ (เหมาทั้ง 10 คอร์ต)
- **เปิดรับสมัครรอบแรก (ระดับแชพเตอร์):** วันนี้ – 31 ธันวาคม 2569

## เว็บแอป แดชบอร์ดทีวี 65" และสื่อประชาสัมพันธ์

- 🏆 **[`tv-ultimate.html`](./tv-ultimate.html) — รุ่นเรือธงฉบับสมบูรณ์ (Ultimate Edition — รวมจุดเด่นครบทั้ง 7 สกิลออกแบบ)** ผสานโครงสร้างอ่านจบใน 3 วินาที (`dashboard-ui-craft`) + โทนสนามคอร์ตเขียว/ดำ/สว่างและตัวจับเวลา 30 นาทีพร้อมกริ่งสนาม (`impeccable`) + แท็บสลับไร้รอยต่อ `clip-path`, การ์ดเด้ง Sonner และแถวอันดับเลื่อนสลับ FLIP บน GPU (`emil-design-eng`) + เส้นสายมินิมอลไร้ความรก (`design-taste-frontend`) + ซูมระยะไกลและลิ้นชักเจาะสถิติรายทีม (`ui-ux-pro-max`) + ผูกสถานะลง URL, กดคอร์ตกรอกแต้มด่วน `⌘K` พร้อมปุ่มเลิกทำ Undo (`web-interface-guidelines`) + ภาษาคนเข้าใจง่ายแยกบริบท “ทีมของฉัน” (`ux-ui-craft`)
- [`tv-vercel-v2.html`](./tv-vercel-v2.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Vercel Web Interface Guidelines — Option 2 (Split-Rail 3-Column Mission Control)** โทนเริ่มต้น Geist Paper Daylight คมชัดสูง แบ่ง 3 คอลัมน์ในจอเดียว (แถบไทม์ไลน์รอบแข่งซ้าย + ผัง 10 คอร์ตกดกรอกแต้มรายคอร์ตพร้อมค้นหาสดตรงกลาง + ตารางอันดับคู่ฟีดผลแมตช์ล่าสุดด้านขวา ใช้ `content-visibility: auto`, GPU `scaleX` ปลอด Layout Thrashing และผูก URL `?slot=&q=&theme=`)
- [`tv-vercel.html`](./tv-vercel.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Vercel Web Interface Guidelines — Option 1 (Geist Dark Monochrome + ⌘K Console)** ผูกสถานะทุกมุมมองไว้ใน URL (`?view=&slot=&chapter=&theme=`), รองรับ WAI-ARIA Roving Tabindex และฟอร์มบันทึกแต้มด่วน `⌘K` พร้อมปุ่มเลิกทำ (Undo 5 วินาที)
- [`tv-promax.html`](./tv-promax.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **UI/UX Pro Max (Design System + WCAG 2.2 AAA + Chapter Inspector)** ระบบ Token 10 ระดับ ปุ่มสัมผัส 48px ปรับซูมระยะมองไกลได้ 3 ระดับ สลับโหมดความคมชัดสูงพิเศษ (AAA High-Contrast) และคลิกชื่อแชพเตอร์เพื่อเปิดลิ้นชักดูสถิติแยกประเภท (WD/XD/MD) พร้อมคิวแข่งทั้งวันได้ทันที
- [`tv-impeccable.html`](./tv-impeccable.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Impeccable Out-of-Distribution Craft (Championship Court Mat & Round Timer)** โลกทัศน์พื้นคอร์ตแบดมินตันสากลสีเขียวเข้มตัดเส้นชอล์กขาวงาช้าง มาพร้อม **นาฬิกานับถอยหลังประจำรอบ 30 นาที / วอร์ม 3 นาที + เสียงกริ่งสนาม** สลับโทนคอร์ตเขียวและงาช้างสว่างได้
- [`tv-emil.html`](./tv-emil.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Emil Design Engineering** (ทาบสลับสีด้วย `clip-path` สองชั้น, แจ้งเตือนสกอร์สดแบบ Sonner Stacked Toasts, เลื่อนสลับอันดับด้วย GPU FLIP `translateY`, ตัวเลขเปลี่ยนด้วย Blur Bridge, Origin-Aware Popover และคีย์ลัด `1–3` แบบไร้ดีเลย์)
- [`tv-taste.html`](./tv-taste.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Design Taste Frontend 2.5 (Editorial Minimal — x.ai / Figma Bar)** พื้นผิว Neutral 95% ฟอนต์ Host Grotesk + Anuphan น้ำหนัก 400/500 กฎ 1 Section ต่อจอ (`100svh`) ขอบซ้าย-ขวาเท่ากันเป๊ะ สลับโทน Evening Ink / Warm Paper ได้
- [`tv-craft-v2.html`](./tv-craft-v2.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Dashboard UI Craft — Option 2 (Spatial 10-Court Grid & Cross-Table Matrix)** แยกผังรายคอร์ต C1–C10 ตรงสนามจริง + กราฟแท่งอันดับ + ตารางเมทริกซ์พบกันหมด N×N (โทนเริ่มต้น Swiss Daylight สลับ OLED Dark ได้)
- [`tv-craft.html`](./tv-craft.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Dashboard UI Craft — Option 1 (Zone Monitor)** โครงสร้าง 4 KPI Hero + การ์ดโซน A/B/C (โทนเริ่มต้น Dark Monitor สลับโทนสว่างได้)
- [`tv.html`](./tv.html) — หน้าแดชบอร์ดจอทีวี 65" รุ่น **Arena Broadcast** (โทนถ่ายทอดสดกีฬา ซิงก์คะแนนสดตัวเดียวกันจาก `index.html`)
- 🏆 **[`index.html`](./index.html) — เว็บแอปโต๊ะควบคุมกลางและจอมือถือประจำงาน (Ultimate Suite เข้าชุดกับ `tv-ultimate.html`)** รองรับ 3 โทนสี (คอร์ตเขียว BWF / โทนเข้ม / โทนสว่าง), แถบปักหมุด “แชพเตอร์ของฉัน”, ลิ้นชักดูสถิติรายทีม, แท็บ `clip-path`, การ์ดแจ้งเตือน Sonner พร้อมปุ่มเลิกทำ (Undo 5 วินาที), รีโมตสั่งจอทีวี 65", ป้ายพิมพ์ QR Code ขนาด A4, เครื่องคำนวณงบ และปุ่มคัดลอกสรุปผลส่ง LINE
- [`poster/poster-v2.html`](./poster/poster-v2.html) — ต้นฉบับโปสเตอร์ประชาสัมพันธ์ V2 (โทนสนามสว่าง ครบ 4 จังหวัดและมติไฟนอลล่าสุด)
- [`poster/bni-badminton-cup-2027-poster.png`](./poster/bni-badminton-cup-2027-poster.png) — ภาพโปสเตอร์ประชาสัมพันธ์ V1 (ขนาด 2160 × 2880 px เรนเดอร์จาก [`poster/poster.html`](./poster/poster.html))

## เอกสารบริหารจัดการแข่งขันและคู่มือระบบดีไซน์

- [`UI_UX_DESIGN_PLAYBOOK.md`](./UI_UX_DESIGN_PLAYBOOK.md) — **คู่มือเปรียบเทียบทั้ง 7 สกิลออกแบบ UI/UX** (สรุปจุดเด่น จุดด้อย ความแตกต่าง วิธีเลือกใช้งาน ข้อควรรู้ และสูตรผสมสกิล พร้อมอ้างอิงไฟล์ตัวอย่างจริงทั้ง 8 หน้าจอในโปรเจกต์นี้)
- [`ANNOUNCEMENT.md`](./ANNOUNCEMENT.md) — ข้อความประชาสัมพันธ์ฉบับไฟนอลสำหรับส่งในกลุ่ม LINE
- [`ONLINE_AND_LINE_KIT.md`](./ONLINE_AND_LINE_KIT.md) — คู่มือเปิดลิงก์เว็บออนไลน์ (GitHub Pages / Cloudflare Pages) และชุดข้อความติดตามการสมัครในกลุ่ม LINE ครบ 3 จังหวะ
- [`ANNOUNCEMENT_REVIEW.md`](./ANNOUNCEMENT_REVIEW.md) — บันทึกรีวิวข้อกังวล ช่องโหว่เชิงปฏิบัติ และเหตุผลการปรับแก้ประกาศ
- [`CHAPTER_ANALYSIS.md`](./CHAPTER_ANALYSIS.md) — ข้อมูลแชพเตอร์ BNI ทั้ง 4 จังหวัดภาคเหนือตอนบน (12 แชพเตอร์) และการวางแผนจำนวนแมตช์
- [`RULES.md`](./RULES.md) — กติกาและระเบียบการแข่งขันฉบับสมบูรณ์ ระบบคะแนนสะสม และเกณฑ์ตัดสิน Tie-Break 4 ขั้นตอน
- [`TOURNAMENT_SCHEDULE.md`](./TOURNAMENT_SCHEDULE.md) — ผังจัดโซนสนาม 10 คอร์ต ไทม์ไลน์วันแข่งขัน ตารางประกบคู่พบกันหมด (6/7/8 ทีม) และแบบฟอร์มใบส่งรายชื่อ
- [`BUDGET_ESTIMATE.md`](./BUDGET_ESTIMATE.md) — ประมาณการงบประมาณ ต้นทุนค่าสนาม/ลูกแบด และตารางเคาะค่าสมัครต่อแชพเตอร์
- [`AGENTS.md`](./AGENTS.md) — แนวทางการทำงานประจำโปรเจกต์และการ Commit/Push อัตโนมัติ
- [`CHATGPT_EXPORT.md`](./CHATGPT_EXPORT.md) — บันทึกประวัติการออกแบบรูปแบบการแข่งขันและสาย Playoffs เบื้องต้น