# ROADMAP ระยะสั้น 2 วัน: Quick Start Network Automation + Security

> **เป้าหมาย:** ภายใน 2 วันทำ pipeline เล็ก ๆ ได้จริง คือ แล็บจำลอง → ส่ง config ด้วย Ansible → ตรวจด้วย Batfish → รันอัตโนมัติด้วย GitHub Actions
> **สมมติฐาน:** มีพื้นฐาน network, security, Linux, Python แล้ว ทบทวนเฉพาะจุดที่พลาด
> **เวลา:** ประมาณ 8–9 ชั่วโมงต่อวัน
> **ระดับที่จะได้:** ใช้งานเป็น (working level) ยังไม่ถึงชำนาญ ส่วนที่ลึกกว่านี้ดูใน ROADMAP ระยะยาว 2 สัปดาห์

---

## ก่อนเริ่ม (30 นาที)

- [ ] ติดตั้ง Ubuntu หรือ WSL2, Docker, Git, Python 3, VS Code
- [ ] ติดตั้ง Containerlab ตามคู่มือ https://containerlab.dev/install/
- [ ] ดึง image ไว้ก่อน (ไฟล์ใหญ่):
  - `docker pull batfish/allinone`
  - `docker pull ghcr.io/nokia/srlinux`
- [ ] ทำแบบทดสอบ 15 ข้อ 1 รอบ จดคะแนนแยกหมวด เพื่อเลือกหัวข้อที่ต้องทบทวนใน Day 1 ช่วงเช้า

---

## DAY 1: สร้างแล็บและส่ง config อัตโนมัติ

### 09:00–10:30 ทบทวนเฉพาะข้อที่พลาด
- [ ] Subnetting, ลำดับ rule ใน ACL, tcpdump, อ่านเขียน YAML ด้วย Python
- แหล่ง: Jeremy's IT Lab (YouTube) เลือกเฉพาะตอนที่ตรงกับข้อที่พลาด

### 10:30–12:00 Docker และ Git
- [ ] Docker: `run`, `ps`, `exec`, `logs`, `network`
- [ ] Git: `branch`, `commit`, `push`, เปิด repo บน GitHub
- แหล่ง: https://docs.docker.com/get-started/

### 13:00–16:00 Containerlab
- [ ] ทำตาม quickstart https://containerlab.dev/quickstart
- [ ] เขียน topology YAML เอง 2–3 node (ใช้ Nokia SR Linux: https://containerlab.dev/manual/kinds/srl)
- [ ] **เป้าหมาย:** node ping หากันได้, ssh เข้า node ได้, `destroy` แล้ว `deploy` ใหม่ได้
- หมายเหตุ: image Arista cEOS ไม่อยู่ใน registry สาธารณะ ต้องสมัครบัญชีดาวน์โหลดเอง จึงแนะนำให้เริ่มด้วย SR Linux

### 16:00–19:00 Ansible
- [ ] แนวคิด: inventory, playbook, module, idempotent
- [ ] เขียน playbook ส่ง config เข้า node ในแล็บ
- แหล่ง:
  - https://docs.ansible.com/ansible/2.9/network/getting_started/index.html (ฉบับเก่า แนวคิดยังใช้ได้ แต่ module ปัจจุบันแยกเป็น collection ตามยี่ห้อ เช่น `cisco.ios`)
  - https://developers.redhat.com/articles/2025/06/23/4-essential-network-automation-use-cases-everyone (ตัวอย่างปี 2025)

### ✅ Checkpoint Day 1
ใช้ Ansible เปลี่ยน config บน node ใน Containerlab ได้โดยไม่ต้องพิมพ์เอง

---

## DAY 2: ตรวจก่อน deploy และใส่ AI

### 09:00–12:00 Batfish
- [ ] รัน `docker run -p 8888:8888 batfish/allinone` (มี Batfish server, Jupyter และ notebook ตัวอย่างมาให้)
- [ ] `pip install pybatfish`
- [ ] ทำ notebook ตามลำดับที่ https://batfish.readthedocs.io/en/latest/public_notebooks.html
  1. Getting Started with Batfish
  2. Analyzing ACLs and firewall rules
  3. Provably safe ACL and firewall changes
- [ ] **เช็ครายการอุปกรณ์ที่ Batfish รองรับ** (หน้า "Supported Network Device and Operating System List" ในเอกสาร) ก่อนเลือก image ของแล็บ
  - ยังไม่ได้ตรวจว่ารองรับ SR Linux หรือไม่ ถ้าไม่รองรับ ให้ใช้ config ตัวอย่างของ Batfish ในส่วนนี้ หรือเลือก image ที่รองรับ

### 13:00–15:00 GitHub Actions
- [ ] เขียน workflow ที่รันเมื่อ push: รันสคริปต์ pybatfish แล้วให้ pipeline ล้มเมื่อเจอ ACL ผิด
- แหล่ง: https://docs.github.com/en/actions/quickstart

### 15:00–17:30 LLM (โบนัส)
- [ ] ติดตั้ง Ollama (https://ollama.com) ดึงโมเดลเล็ก
- [ ] เรียกจาก Python ให้สร้าง ACL เป็น JSON หรือ YAML จากคำอธิบายภาษาไทย

### 17:30–19:00 รวมเป็น mini project
- [ ] push config ผิด 3 แบบ: ACL ผิดลำดับ, subnet ซ้ำ, เปิด SSH ให้ทั้งโลก
- [ ] pipeline ต้องจับได้ครบทั้ง 3 แบบ และ config ที่ถูกต้องต้องผ่าน

### ✅ Checkpoint Day 2
Batfish บอกได้ว่า ACL ที่ตั้งใจให้บล็อก SSH บล็อกได้จริงหรือไม่

---

## ถ้าเวลาไม่พอ ให้ตัดตามลำดับนี้

1. ตัดส่วน LLM ก่อน (เป็นโบนัส)
2. ใช้ config ตัวอย่างของ Batfish แทนการต่อเข้าแล็บเอง
3. ตัด GitHub Actions ไปทำวันถัดไป และรัน Batfish ด้วยมือก่อน

---

## ข้อควรระวัง

- ทดลองสแกนหรือโจมตีเฉพาะใน **แล็บที่แยกขาดของตัวเอง** เท่านั้น (พ.ร.บ.คอมพิวเตอร์ 2560)
- RAM 16 GB พอสำหรับแล็บเล็ก แต่รัน Containerlab + Batfish + LLM พร้อมกันจะตึง ให้รันทีละส่วน
- GitHub-hosted runner เข้าถึงแล็บในเครื่องตัวเองไม่ได้ ใน 2 วันนี้ให้ใช้ Actions เพื่อ "ตรวจ" เท่านั้น ส่วน deploy ทำด้วยมือหรือรันในเครื่อง

---

## ต่อจากนี้

ทำ checkpoint ครบทั้ง 2 วันแล้ว ไปต่อที่ **ROADMAP ระยะยาว 2 สัปดาห์** เพื่อเจาะลึกและเตรียมหัวข้อ project
