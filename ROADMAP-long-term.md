# ROADMAP ระยะยาว 2 สัปดาห์: จาก Quick Start สู่ต้นแบบ project

> **เป้าหมาย:** จบ 2 สัปดาห์แล้วมี (1) Git repo ที่มีแล็บและ pipeline ใช้งานได้ (2) ตัวเลขวัดผลชุดแรก (3) proposal 1 หน้า พร้อมคุยกับอาจารย์ที่ปรึกษา
> **ต้นแบบที่ทำ:** LLM เสนอ config → Batfish ตรวจ → ผ่านจึง deploy
> **เวลา:** ประมาณ 3–5 ชั่วโมงต่อวัน (วันที่ 1–2 ใช้ 8–9 ชั่วโมง)

---

## ภาพรวม

| ช่วง | ธีม | ผลลัพธ์ท้ายช่วง |
|---|---|---|
| วันที่ 1–2 | Quick Start | pipeline เล็ก ๆ ทำงานได้ (ดูไฟล์ ROADMAP ระยะสั้น 2 วัน) |
| วันที่ 3–7 | แล็บและ automation ให้แน่น | แล็บ routing 3 node, playbook แบบ template, ACL linter, Suricata ตรวจจับ scan ได้ |
| วันที่ 8–10 | ตรวจก่อน deploy | pipeline ที่ Batfish เป็นด่านตรวจตาม policy ของตัวเอง |
| วันที่ 11–13 | AI + วัดผล | ลูป LLM → Batfish พร้อมตัวเลข baseline เทียบ |
| วันที่ 14 | สรุปเป็นหัวข้อ | proposal 1 หน้า |

---

## สัปดาห์ที่ 1: สร้างแล็บและ automation ให้แน่น

### วันที่ 1–2: Quick Start
- [ ] ทำตามไฟล์ **ROADMAP ระยะสั้น 2 วัน** ให้ครบทั้ง 2 checkpoint

### วันที่ 3: Containerlab หลาย node
- [ ] สร้างแล็บ router 3 ตัวต่อกันเป็นสามเหลี่ยม (FRRouting หรือ image ที่ใช้ได้) ตั้ง OSPF
- [ ] ตัดลิงก์ 1 เส้น แล้วใช้ `tcpdump` ยืนยันว่า traffic เปลี่ยนเส้นทาง
- **ส่งมอบ:** ไฟล์ topology (`.clab.yml`) ใน Git พร้อม README สั้น ๆ
- แหล่ง: https://containerlab.dev (หมวด Lab examples)

### วันที่ 4: Ansible ระดับถัดไป
- [ ] Inventory แบบมี group และ variables
- [ ] Jinja2 template: เก็บข้อมูลเป็น YAML แล้วให้ Ansible สร้าง config ให้
- [ ] Handlers และการทำให้ playbook รันซ้ำแล้วผลไม่เปลี่ยน (idempotent)
- **ส่งมอบ:** playbook ที่สร้าง ACL จากไฟล์ข้อมูล YAML ไฟล์เดียว
- แหล่ง: https://docs.ansible.com (ส่วน Network และ Templating)

### วันที่ 5: Firewall และ ACL Linter
- [ ] ตั้ง nftables บน Linux node ให้แผนกหนึ่งเข้าถึงได้เฉพาะ server ที่กำหนด
- [ ] เขียน Python linter อ่านไฟล์ ACL (YAML) แล้วเตือนเมื่อเจอ `permit any any` หรือ rule ที่ถูก rule ก่อนหน้าบังไว้
- **ส่งมอบ:** linter พร้อม test case อย่างน้อย 5 แบบที่ผ่านทั้งหมด
- ข้อนี้คือต้นแบบเล็ก ๆ ของสิ่งที่ Batfish ทำ ช่วยให้เข้าใจ Batfish ลึกขึ้น

### วันที่ 6: Suricata (และ Wazuh ถ้าเครื่องไหว)
- [ ] รัน Suricata บน node หนึ่งในแล็บ
- [ ] ใช้ nmap สแกนจากอีก node ในแล็บเดียวกัน แล้วอ่าน alert ใน `eve.json`
- [ ] เขียนสรุป 1 หน้า: อะไรถูกตรวจจับ อะไรหลุด
- Wazuh เป็นตัวเลือก ถ้า RAM 16 GB ให้รันแยกจาก Containerlab ทีละตัว
- แหล่ง: https://docs.suricata.io และ https://documentation.wazuh.com
- **เฉพาะในแล็บที่แยกขาดเท่านั้น**

### วันที่ 7: พักและทบทวน
- [ ] ทำแบบทดสอบ 15 ข้อซ้ำ เทียบกับคะแนนก่อนเริ่ม
- [ ] จัด repo ให้เรียบร้อย เขียน README ของแต่ละโฟลเดอร์
- [ ] จดว่าอะไรยังไม่เข้าใจ เก็บไว้ถามหรือค้นในสัปดาห์หน้า

---

## สัปดาห์ที่ 2: ตรวจก่อน deploy, AI และตัวเลขวัดผล

### วันที่ 8: Batfish ลึกขึ้น
- [ ] ทำ notebook ที่เหลือใน https://batfish.readthedocs.io/en/latest/public_notebooks.html เช่น Validating configuration settings, Uncovering configuration and behavior drift
- [ ] ลองคำถามประเภท ACL/filter และ reachability กับ config ของแล็บตัวเอง
- [ ] เช็ครายการอุปกรณ์ที่ Batfish รองรับก่อนเลือก image (ยังไม่ได้ตรวจว่ารองรับ SR Linux)
- **ส่งมอบ:** สคริปต์ Python ที่โหลด config เข้า Batfish แล้วพิมพ์ผลตรวจ

### วันที่ 9: เขียน policy ของตัวเอง
- [ ] กำหนดกฎอย่างน้อย 5 ข้อ เช่น ห้าม `permit any any`, SSH ต้องมาจาก subnet จัดการเท่านั้น, แผนก A เข้าถึงแผนก B ไม่ได้
- [ ] เขียนเป็นสคริปต์ตรวจ แต่ละกฎแยกเป็นฟังก์ชัน
- **ส่งมอบ:** ไฟล์ policy + สคริปต์ที่คืน exit code ไม่เป็นศูนย์เมื่อผิดกฎ

### วันที่ 10: CI/CD ครบวงจร
- [ ] GitHub Actions รันสคริปต์ตรวจจากวันที่ 9 ทุกครั้งที่ push หรือเปิด pull request
- [ ] ทดสอบ push config ผิด 3 แบบ pipeline ต้องจับได้ทั้งหมด
- [ ] ส่วน deploy: GitHub-hosted runner เข้าแล็บในเครื่องเราไม่ได้ ทางเลือกคือ (ก) ให้ Actions ตรวจอย่างเดียวแล้ว deploy ด้วย Ansible ในเครื่อง (ข) ใช้ self-hosted runner (ค) รัน Containerlab บน GitHub Codespaces (สไลด์ SharkFest 2025 ระบุว่า Containerlab ทำงานร่วมกับ Codespaces ได้และมีโควตาฟรี ให้เช็คเงื่อนไขล่าสุดเอง)
- **ส่งมอบ:** pipeline ที่ผ่านเมื่อ config ถูก และล้มเมื่อ config ผิด พร้อมภาพหน้าจอผลรัน

### วันที่ 11: LLM สร้าง config
- [ ] ติดตั้ง Ollama ดึงโมเดลเล็กหนึ่งตัว (และถ้ามี ลอง API ของ cloud เทียบ)
- [ ] ทำชุดโจทย์ **15–20 ข้อ** เป็นภาษาไทย เช่น "อนุญาตให้ subnet X เข้า web server พอร์ต 443 เท่านั้น" พร้อมเฉลยว่าผลที่ถูกต้องควรเป็นอย่างไร
- [ ] บังคับให้ LLM ตอบเป็น JSON/YAML ที่โปรแกรมอ่านได้
- **ส่งมอบ:** ไฟล์โจทย์ + สคริปต์ที่ให้ LLM สร้าง config ต่อข้อ

### วันที่ 12: ลูป LLM → ตรวจ → แก้ใหม่
- [ ] **Baseline:** ส่ง config ที่ LLM สร้างเข้า policy check ครั้งเดียว นับว่าผ่านกี่ข้อ
- [ ] **ลูป:** ถ้าไม่ผ่าน ส่งผลที่ตรวจพบกลับให้ LLM แก้ ทำซ้ำไม่เกิน 3 รอบ นับว่าผ่านกี่ข้อ
- **ส่งมอบ:** ตารางเปรียบเทียบอัตราผ่าน baseline กับแบบมีลูป

### วันที่ 13: วัดผลและวิเคราะห์ความล้มเหลว
- [ ] ตัวชี้วัด: อัตราผ่านครั้งแรก, อัตราผ่านหลังลูป, จำนวนรอบเฉลี่ย, เวลาต่อข้อ
- [ ] แยกประเภทข้อที่ยังล้มเหลว เช่น ลำดับ rule ผิด, subnet ผิด, format เสีย
- [ ] ทดสอบ 1 กรณีที่ใส่ข้อความหลอกใน prompt หรือ log เพื่อดูว่า LLM ถูกหลอกได้หรือไม่ (prompt injection)
- **ส่งมอบ:** รายงานสั้น 1–2 หน้า พร้อมตารางและกราฟ 1 รูป

### วันที่ 14: สรุปเป็นหัวข้อ project
- [ ] เขียน proposal 1 หน้า: ปัญหา, คำถามวิจัย, วิธีการ, ตัวชี้วัด, สิ่งที่เปรียบเทียบด้วย, ขอบเขต, timeline 2 เทอม
- [ ] ใช้ตัวเลขจากวันที่ 12–13 เป็นหลักฐานว่าแนวคิดเป็นไปได้
- [ ] นัดอาจารย์ที่ปรึกษา และเตรียมคำถามที่เก็บไว้จากวันที่ 7

---

## โครงสร้าง repo ที่แนะนำ

```
network-security-lab/
├── lab/            # topology ของ Containerlab
├── ansible/        # inventory, playbook, templates
├── policy/         # กฎที่ใช้ตรวจ และสคริปต์ linter
├── ci/             # workflow ของ GitHub Actions
├── llm/            # โจทย์ ชุดทดสอบ สคริปต์เรียก LLM
├── results/        # ตารางและกราฟผลวัด
└── README.md
```

---

## ถ้าตามแผนไม่ทัน

- **ตัดก่อน:** Wazuh (วันที่ 6), การเทียบ LLM บน cloud (วันที่ 11), prompt injection test (วันที่ 13)
- **ห้ามตัด:** วันที่ 9–10 (policy + CI/CD) และวันที่ 12 (ลูป + ตัวเลข) เพราะเป็นแกนของ proposal
- ถ้าชุดโจทย์ 15–20 ข้อมากไป ให้เริ่มที่ 10 ข้อ แล้วค่อยขยาย

---

## แหล่งเรียนรู้รวม

- Jeremy's IT Lab (YouTube): ทบทวน network พื้นฐาน
- Containerlab: https://containerlab.dev
- Ansible: https://docs.ansible.com
- Batfish notebooks: https://batfish.readthedocs.io/en/latest/public_notebooks.html
- GitHub Actions: https://docs.github.com/en/actions/quickstart
- Ollama: https://ollama.com
- Suricata: https://docs.suricata.io
- Wazuh: https://documentation.wazuh.com

---

## ข้อควรระวัง

- ทดลองสแกนหรือโจมตีเฉพาะใน **แล็บที่แยกขาดของตัวเอง** และแจ้งอาจารย์ที่ปรึกษา (พ.ร.บ.คอมพิวเตอร์ 2560)
- ผลของ LLM เปลี่ยนได้ตามโมเดลและรอบที่รัน ให้บันทึกชื่อโมเดล เวอร์ชัน และค่า temperature ทุกครั้ง
- ตัวเลขจาก 2 สัปดาห์นี้เป็นผลเบื้องต้นจากชุดโจทย์เล็ก ใช้ยืนยันความเป็นไปได้ ยังไม่ใช่ผลวิจัยสุดท้าย
