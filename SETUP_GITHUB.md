# راهنمای راه‌اندازی GitHub Repository

این سند مرحله‌به‌مرحله توضیح می‌دهد چگونه این بسته را به یک repository حرفه‌ای روی GitHub تبدیل کنید.

---

## پیش‌نیازها

۱. **حساب GitHub** — اگر ندارید، در https://github.com ثبت‌نام کنید (رایگان)
۲. **Git نصب‌شده روی کامپیوتر** — بررسی با `git --version`
   - اگر ندارید: https://git-scm.com/downloads
۳. **(اختیاری) GitHub Desktop** — رابط گرافیکی ساده‌تر برای کسانی که command line دوست ندارند: https://desktop.github.com

---

## مرحله ۱: استخراج فایل‌ها

۱. فایل ZIP پروژه را در یک پوشه روی کامپیوتر استخراج کنید
۲. به آن پوشه بروید — باید `README.md`، `LICENSE`، `CITATION.cff` و پوشه‌های `code/`، `data/`، `docs/` و غیره را ببینید

---

## مرحله ۲: ساخت repository جدید روی GitHub

۱. به https://github.com/new بروید
۲. تنظیمات:
   - **Repository name**: `platform-driver-research` (یا اسم دلخواه)
   - **Description**: یک خط کوتاه، مثلاً: "Replication data and code for: Algorithmic management and distributional justice in Tehran's ride-hailing platforms"
   - **Public** را انتخاب کنید (برای دسترسی همگانی به مقاله)
   - **هیچ‌کدام** از گزینه‌های "Add README"، "Add .gitignore"، "Choose a license" را تیک نزنید (چون این فایل‌ها را خودمان داریم)
۳. روی **Create repository** کلیک کنید

GitHub یک صفحه با راهنمای دستورات نشان می‌دهد. آن دستورات را در ادامه استفاده می‌کنیم.

---

## مرحله ۳: آپلود فایل‌ها (دو روش)

### روش الف — Command Line (پیشنهاد شده)

پنجره ترمینال/Command Prompt را در پوشه پروژه باز کنید و این دستورات را اجرا کنید (یکی‌یکی):

```bash
# تنظیم اولیه (فقط اولین بار)
git config --global user.name "Jalil Ahmadpour"
git config --global user.email "your-email@example.com"

# مقداردهی اولیه
git init
git branch -M main

# افزودن همه فایل‌ها
git add .

# اولین commit
git commit -m "Initial release: Article 1 replication package (v0.1.0)"

# اتصال به GitHub (URL را از صفحه GitHub خودتان کپی کنید)
git remote add origin https://github.com/USERNAME/platform-driver-research.git

# آپلود
git push -u origin main
```

GitHub نام کاربری و یک Personal Access Token می‌خواهد (نه password).
ساخت token: https://github.com/settings/tokens → Generate new token (classic) → دسترسی `repo` را بدهید.

### روش ب — GitHub Desktop (آسان‌تر)

۱. GitHub Desktop را باز کنید
۲. File → Add Local Repository → پوشه پروژه را انتخاب کنید
۳. روی "create a repository" کلیک کنید
۴. اولین commit را با توضیح "Initial release" انجام دهید
۵. Publish repository → نام و توضیح را تنظیم کنید → Publish

---

## مرحله ۴: جایگزینی placeholderها

پس از آپلود، چند مورد را باید به‌روزرسانی کنید:

### الف) جایگزینی `USERNAME` با نام کاربری GitHub شما

در این فایل‌ها به‌جای `USERNAME` نام کاربری GitHub خود را بنویسید:
- `README.md` (چند جا)
- `CITATION.cff` (دو جا)

می‌توانید این کار را روی GitHub انجام دهید (پنسل ویرایش هر فایل) یا روی کامپیوتر و سپس commit/push کنید.

### ب) ایمیل خودتان

در `CITATION.cff` می‌توانید فیلد ایمیل به authors اضافه کنید:
```yaml
authors:
  - family-names: Ahmadpour
    given-names: Jalil
    email: your-email@example.com
    affiliation: "Allameh Tabataba'i University, Tehran, Iran"
```

---

## مرحله ۵: گرفتن DOI از Zenodo (برای citation رسمی)

برای اینکه کسی بتواند به‌صورت رسمی به repository ارجاع دهد، نیاز به DOI دارید. Zenodo (CERN) این را رایگان می‌دهد.

۱. به https://zenodo.org بروید و با حساب GitHub خود وارد شوید
۲. به https://zenodo.org/account/settings/github/ بروید
۳. repository خود را پیدا کنید و ON بزنید
۴. به GitHub برگردید → Releases → Draft a new release
۵. Tag: `v0.1.0`، Title: "Article 1 replication package", Description: متن CHANGELOG
۶. Publish release
۷. Zenodo خودکار یک DOI تولید می‌کند (چند دقیقه بعد)

سپس در `README.md` و `CITATION.cff`، `PLACEHOLDER` در URL DOI را با DOI واقعی جایگزین کنید.

---

## مرحله ۶: تنظیمات repository (روی GitHub)

به Settings repository بروید و این تنظیمات را بررسی کنید:

### General
- **Default branch**: main ✓
- **Features**:
  - ☑ Issues (برای دریافت گزارش از کاربران)
  - ☑ Preserve this repository (برای آرشیو دائمی)
  - ☐ Wikis (نیاز نیست؛ مستندات در `docs/`)
  - ☐ Sponsorships (مرتبط نیست)

### Pages (اختیاری ولی توصیه شده)
اگر می‌خواهید یک صفحه وب زیبا برای repository داشته باشید:
- Source: Deploy from a branch
- Branch: main, /docs
- این کاری می‌کند که `docs/` به‌صورت یک سایت نمایش داده شود

### About (سمت راست بالای repository)
- **Description**: یک جمله کوتاه
- **Website**: لینک Zenodo یا سایت مقاله (وقتی منتشر شد)
- **Topics**: `gig-economy`, `algorithmic-management`, `platform-work`, `iran`, `tehran`, `labour-economics`, `replication-data`, `reproducible-research`

این Topicها باعث می‌شود repository در جستجوها پیدا شود.

---

## مرحله ۷: بررسی ظاهر نهایی

پس از همه تنظیمات، repository شما باید این موارد را نشان دهد:

✅ README.md به‌صورت زیبا با badge ها
✅ ساختار پوشه‌ها قابل ناوبری
✅ LICENSE قابل تشخیص توسط GitHub
✅ Citation رسمی (دکمه "Cite this repository" بالا سمت راست)
✅ Releases و Tag ها
✅ Actions (CI سبز) — اگر تست‌ها pass شوند

---

## مرحله ۸: افزودن DOI در مقاله

پس از گرفتن DOI، دو جا را در مقاله به‌روز کنید:

۱. در `manuscripts/article1/article.md`:
   بخش "Data availability statement"، عبارت `[repository name and DOI to be inserted on acceptance]` را با DOI واقعی جایگزین کنید.

۲. هنگام ارسال نهایی به ELRR، DOI را در فایل cover letter ذکر کنید.

---

## نکات حرفه‌ای

### چرا به این repository نیاز است؟
- **Reproducibility**: ژورنال‌های معتبر امروز انتظار دارند داده و کد در دسترس باشد
- **Citability**: می‌توانید به repository به‌صورت مستقل ارجاع دهید
- **Visibility**: کارتان قابل کشف و استفاده می‌شود
- **CV**: یک repository حرفه‌ای روی GitHub، اعتبار آکادمیک شماست

### نگه‌داری بلندمدت
- پس از انتشار مقاله، یک Release جدید (`v1.0.0`) بسازید با تگ "Published article"
- اگر اصلاحاتی پس از داوری انجام دادید، Release جدید (`v1.0.1`) بسازید
- ABM را در `abm/` اضافه کنید برای `v0.2.0`

### اگر نیاز به کمک داشتید
- GitHub Docs: https://docs.github.com/en/get-started
- Zenodo + GitHub guide: https://guides.github.com/activities/citable-code/

---

## چک‌لیست نهایی قبل از مشخص‌کردن "Public"

- [ ] هیچ فایل حاوی اطلاعات شخصی (PII) آپلود نشده
- [ ] فایل‌های موقت و cache در `.gitignore` لیست شده‌اند
- [ ] LICENSE درست و واضح است
- [ ] README دارای دستورالعمل reproduction است
- [ ] اسکریپت `reproduce_main_results.py` تست شده و کار می‌کند
- [ ] codebook کامل و قابل فهم است
- [ ] اطلاعات ethical در `data/README.md` شفاف است
- [ ] USERNAME در همه جا با نام واقعی شما جایگزین شده

موفق باشید! 🎓
