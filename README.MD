# 🔥 Fuzzy Logic Smart Heater

## 📌 Overview

This project is a simple **smart heater control system** built using Python and Fuzzy Logic.

The system automatically determines the appropriate heater power based on the current temperature, simulating how intelligent systems make decisions in real-world applications.

---

## 🧠 How It Works

Instead of using traditional conditions (if/else), this project uses **Fuzzy Logic**, which allows the system to handle uncertainty and make more flexible decisions.

The system takes temperature as input and produces heater power as output.

---

## 🌡️ Input & Output

* **Input:** Temperature (0°C → 40°C)
* **Output:** Heater Power (0% → 100%)

---

## ⚙️ Fuzzy Sets

### Temperature:

* Cold
* Comfortable
* Hot

### Heater:

* Low
* Medium
* High

---

## 📏 Rules

* If temperature is **Cold** → Heater is **High**
* If temperature is **Comfortable** → Heater is **Low**
* If temperature is **Hot** → Heater is **Low**

---

## 🛠️ Technologies Used

* Python
* NumPy
* Matplotlib
* scikit-fuzzy

---

## ▶️ How to Run

1. Install requirements:

```bash id="w2k8d1"
pip install numpy matplotlib scikit-fuzzy
```

2. Run the program:

```bash id="x93nla"
python main.py
```

---

## 📊 Output

* Displays heater power based on input temperature
* Shows graphical representation of fuzzy sets

---

## 🎯 Learning Objectives

* Understand Fuzzy Logic concepts
* Apply fuzzy rules in real systems
* Build intelligent control systems

---

## 🚀 Future Improvements

* Add GUI interface
* Control real hardware (Arduino / IoT)
* Improve rules and accuracy

---

## 👨‍💻 Author

Aiham Alqasem

---

## ⭐ Note

This project was built as part of my learning journey in Artificial Intelligence and intelligent systems.
