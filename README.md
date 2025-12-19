
# Sephra-Py: Singularity-Tolerant Numeric Framework

---
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/)
[![Status](https://img.shields.io/badge/status-stable-green.svg)]()

---

<p align="center">
  <b>Select Language / انتخاب زبان</b><br>
</p>

<details>
<summary id="english">🇺🇸 <b>English Version (Click to expand)</b></summary>

### 📌 Overview
**Sephra-Py** is the official Python implementation of the **Σ ephra Number System** — a non-standard, non-associative computational framework designed to handle **singular arithmetic**, including division by zero, **without information loss**.

Unlike IEEE 754 floating-point arithmetic that collapses invalid operations into `NaN` or `Infinity`, Sephra preserves singular events by isolating them into a dedicated **Esper component (↯)**.  
This enables **reversibility**, symbolic inspection, and exact singularity analysis.

### 🚀 Key Features
- **Division by Zero is Legal**: Operations like `a / 0` produce a structured singular state (**↯**).
- **Zero Interaction Principle**: Singular values retain enough information to recover the original numerator.
- **Singularity-Aware Math**: Built-in support for `sin`, `exp`, `log` via first-order Taylor expansion logic.
- **Physics-Friendly**: Safe evaluation of expressions like $k/r$ at $r = 0$ without infinities.

### 📦 Installation
```bash
git clone [https://github.com/Dtera-dev/Sephra-Py.git](https://github.com/Dtera-dev/Sephra-Py.git)
cd Sephra-Py
pip install .

```

### 🧪 Example

```python
from sephra import Sigma

x = Sigma(5)
y = x / 0

print(y)        # ↯(5)
print(y * 0)    # 5

```

### 📜 License

MIT License.

</details>

---

<details dir="rtl">
<summary id="persian">🇮🇷 <b>نسخه فارسی (برای مشاهده کلیک کنید)</b></summary>
<div dir="rtl">

### 📌 معرفی

**Sephra-Py** پیاده‌سازی رسمی پایتونی از **سیستم عددی Σephra** است؛ یک چارچوب محاسباتی غیر‌استاندارد که برای **مدیریت تکینگی‌ها** (مانند تقسیم بر صفر) **بدون از دست رفتن اطلاعات** طراحی شده است.

برخلاف محاسبات IEEE 754 که عملیات نامعتبر را به `NaN` تبدیل می‌کنند، Sephra این رویدادها را در مؤلفه‌ای مجزا به نام **Esper (↯)** نگه می‌دارد که باعث **برگشت‌پذیری محاسبات** می‌شود.

### 🚀 ویژگی‌های کلیدی

* **تقسیم بر صفر مجاز است**: عبارت `a / 0` باعث توقف برنامه نمی‌شود و یک حالت تکین (**↯**) تولید می‌کند.
* **اصل تعامل با صفر**: اطلاعات صورت کسر در تکینگی ذخیره شده و قابل بازیابی است.
* **توابع ریاضی هوشمند**: پشتیبانی از `sin` و `exp` با استفاده از بسط تیلور مرتبه اول.
* **ایمن برای فیزیک**: محاسبه عباراتی مثل  در  بدون انفجار عددی.

### 📦 نصب

```bash
git clone [https://github.com/Dtera-dev/Sephra-Py.git](https://github.com/Dtera-dev/Sephra-Py.git)
cd Sephra-Py
pip install .

```

### 🧪 مثال

```python
from sephra import Sigma

x = Sigma(5)
y = x / 0

print(y)        # ↯(5)
print(y * 0)    # 5

```

### 📜 مجوز

MIT (استفاده و تغییر آزاد است).

</div>
</details>