# 🔑 Open AG Patcher (TahaRix Edition)

<p align="center">
  <a href="https://taharix.dev"><img src="https://img.shields.io/badge/Developer-TahaRix-blue?style=for-the-badge&logo=googlechrome&logoColor=white" alt="Developer TahaRix"></a>
  <a href="https://t.me/TahaRix"><img src="https://img.shields.io/badge/Telegram-@TahaRix-2CA5E0?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
  <a href="https://t.me/TahaRixCH"><img src="https://img.shields.io/badge/Channel-@TahaRixCH-blue?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram Channel"></a>
  <a href="./LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-green?style=for-the-badge" alt="GPL-3.0 License"></a>
</p>

---

## 🌐 زبان / Languages
* [فارسی (Persian)](#-معرفی-پروژه-به-فارسی)
* [English](#-english-overview)

---

## 🇮🇷 معرفی پروژه (به فارسی)

**Open AG Patcher (نسخه طاها ریکس - TahaRix)** ابزاری متن‌باز و همه‌جانبه جهت دور زدن محدودیت‌های جغرافیایی و تحریم‌های منطقه‌ای محصولات **Google Antigravity** بدون نیاز به فیلترشکن (VPN) و بدون نیاز به تغییر ریجن حساب گوگل است.

این ابزار از تمامی محصولات اکوسیستم آنتی‌گراویتی پشتیبانی می‌کند:
1. **Antigravity IDE** (محیط توسعه رسمی بر پایه VS Code)
2. **Antigravity CLI (`agy`)** (ابزار قدرتمند خط فرمان ترمینال)
3. **Antigravity 2.0 و نسخه‌های جدیدتر تا `2.40.0` (`language_server`)** (سرور زبان اختصاصی بر پایه Go)
4. **افزونه رسمی Google Antigravity در VS Code**

> در باینری‌های منتشرشده‌ی `2.40.1`، ماژول AGY داخل بسته نیست؛ بنابراین برنامه بدون traceback اجرا می‌شود، اما patch باینری Antigravity CLI و VS Code در این buildها در دسترس نیست.

### ✨ قابلیت‌ها و بهینه‌سازی‌های این نسخه:
* **حذف خطای `Eligibility check failed`:** اصلاح مستقیم گیت‌های باینری جهت جلوگیری از مسدودسازی موقعیت مکانی در حالت Print Mode (`agy -p`).
* **فعال‌سازی `hasValidAuth` درون باینری CLI:** دور زدن اعتبارسنجی اولیه توکن‌ها.
* **شناسایی خودکار مسیرهای سیستم در لینوکس و ویندوز:** بدون نیاز به وارد کردن دستی مسیر فایل‌ها (`~/.local/bin/agy`, `/opt/antigravity`, ...).
* **عدم نیاز به دسترسی Root / sudo برای برنامه‌های محلی کاربر.**
* **سیستم پشتیبان‌گیری خودکار و امن (`.agybak`):** امکان بازگردانی فایل‌های اصلی به حالت اولیه در هر زمان با یک کلیک.
* **پشتیبانی از Antigravity 2.40.0:** تشخیص خودکار نسخه نصب‌شده، انتخاب gate جدید برای `2.40.0+` و حفظ gate قدیمی برای نسخه‌های پایین‌تر.
* **پشتیبانی معماری‌های مختلف:** Windows x64/x86/ARM64، Linux x64/ARM64 و macOS Universal2.
* **بدون تلمتری، بدون کلید یا وابستگی‌های پنهان:** کاملاً متن‌باز و امن.

---

## 🇬🇧 English Overview

**Open AG Patcher (TahaRix Edition)** is an open-source cross-platform utility to bypass regional lockouts and eligibility checks on Google Antigravity developer tools without requiring a VPN or changing your Google Account region.

### Supported Targets:
- **Antigravity IDE:** Patches `main.js` to enable internal developer mode (`isGoogleInternal = true`).
- **Antigravity CLI (`agy`):** Patches Go machine code gates (`eligibility screen`, `hasValidAuth`, and `print-mode rcx check`).
- **Antigravity 2.0 and newer, including `2.40.0` (`language_server`):** Detects the installed version and selects the matching x64/ARM64 gate, preserving legacy gate support.
- **VS Code Extension (`google.google-antigravity`):** Patches the downloaded companion `agy` binary and restores it from backup.

> **Packaged build note:** The `2.40.1` release does not include the AGY module. The app starts without an import traceback, but Antigravity CLI and VS Code binary patch operations are unavailable in these packaged builds.

---

## 🚀 راهنمای نصب و اجرا (Quick Start)

### لینوکس (Linux)

#### ۱. استفاده از فایل اجرایی آماده (Standalone Binary):
نیازی به نصب پایتون یا هیچ پیش‌نیازی ندارید:
```bash
# دانلود آخرین نسخه یا کلون ریپازیتوری
git clone https://github.com/TahaRix/open-antigravity-patcher.git
cd open-antigravity-patcher

# دادن دسترسی اجرا و اجرا
chmod +x Open_AG_Patcher_Linux
./Open_AG_Patcher_Linux
```

#### ۲. اجرا از طریق سورس پایتون:
```bash
cd source
pip install -r requirements.txt
python3 main.py
```

### ویندوز (Windows)
1. مناسب‌ترین فایل اجرایی را از [Releases](https://github.com/TahaRix/open-antigravity-patcher/releases): `Windows_x64.exe`, `Windows_x86.exe` یا `Windows_arm64.exe` دانلود کنید.
2. روی فایل راست‌کلیک کرده و **Run as Administrator** را انتخاب کنید.
3. در منوی بازشده گزینه مورد نظر را انتخاب نمایید.

یا از سورس پایتون:
```powershell
cd source
pip install -r requirements.txt
python main.py
```

---

## 🛠️ ساخت باینری از سورس (Build from Source)

اگر تمایل دارید خودتان فایل اجرایی را کامپایل کنید. نسخه فعلی پچر `2.40.1` است:

### لینوکس:
```bash
cd source
pip install -r requirements.txt
pyinstaller --onefile \
  --icon=icon.ico \
  --name="Open_AG_Patcher_Linux" \
  --hidden-import=packaging \
  --hidden-import=packaging.version \
  --hidden-import=packaging.specifiers \
  --hidden-import=packaging.requirements \
  --clean \
  main.py
```

### ویندوز:
```powershell
cd source
pip install -r requirements.txt
pyinstaller --onefile --uac-admin --icon=icon.ico --name="Open_AG_Patcher_Windows_x64" --noupx --clean --version-file=version.txt main.py
```

---

## 🤖 GitHub Actions CI/CD

این ریپازیتوری مجهز به پایپ‌لاین خودکار **GitHub Actions** است:
با هر `push` یا ساخت `tag`، باینری‌های پشتیبانی‌شده به صورت اتوماتیک کامپایل می‌شوند:
* Windows x64, x86 & ARM64
* Linux x64 & ARM64
* macOS Universal2 (Intel و Apple Silicon)

---

## 👤 سازنده و ارتباطات (Developer & Socials)

* **سازنده:** طاها ریکس (TahaRix)
* **وب‌سایت شخصی:** [taharix.dev](https://taharix.dev)
* **آیدی تلگرام:** [@TahaRix](https://t.me/TahaRix)
* **کانال تلگرام:** [@TahaRixCH](https://t.me/TahaRixCH)
* **گیت‌هاب:** [github.com/TahaRix](https://github.com/TahaRix)

---

## 📄 لایسنس (License)

این پروژه تحت مجوز **GPL-3.0** منتشر شده است.
- تمامی توسعه‌ها و بهینه‌سازی‌ها توسط **TahaRix** ارائه گردیده است.
