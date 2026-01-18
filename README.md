# 🛡 Web Application Firewall (WAF) Simulator

An interactive **Web Application Firewall simulation** built using **Flask**, **JavaScript**, and **Chart.js**.  
This project demonstrates how WAFs inspect requests, detect attacks, block malicious payloads, and visualize traffic in real time.

---

## 🔹 Features
- Request inspection (XSS, SQL Injection, Command Injection)
- Real-time ALLOW / BLOCK decisions
- Live traffic statistics (Allowed vs Blocked)
- Interactive dashboard (AJAX-based)
- Attack logging system
- Cybersecurity-themed UI

---

## 🔹 Tech Stack
- Python (Flask)
- HTML, CSS, JavaScript
- Chart.js
- Jinja2

---

## 🔹 Project Structure
waf_simulator/
├── app.py
├── waf.py
├── rules.py
├── templates/
│ └── index.html
├── static/
│ ├── style.css
│ └── script.js
└── README.md


---

## 🔹 How to Run

```bash
pip install flask
python app.py


http://127.0.0.1:5000


Sample TEST payloads
<script>alert(1)</script>
' OR '1'='1
; whoami
hello world


🔹 Disclaimer

This project is created strictly for educational purposes to demonstrate defensive cybersecurity concepts.
No real attacks are performed.

👩‍💻 Author

Thanushhri