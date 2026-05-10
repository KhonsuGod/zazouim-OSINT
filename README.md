# Zazouim OSINT

**Subtitle:** OSINT from moon  
**Type:** Local-only educational desktop GUI (PySide6)

Zazouim OSINT is a dark, terminal-inspired desktop app for **local dummy dataset viewing only**.  
It does **not** perform scraping, API calls, social lookup, phone intelligence lookup, geolocation, tracking, or any external enrichment.

---

## Features

- Phone-gate unlock flow before profile access
- Accepts normalized test input formats:
  - `6287899863104`
  - `+6287899863104`
  - `087899863104`
- Dark Kali-like cyber dashboard UI
- Sidebar navigation:
  - Dashboard
  - Profile
  - Tags
  - Privacy
  - About
  - Lock / New Scan
- Privacy Mode **ON by default**:
  - Name initials masking
  - Phone masking
  - Generalized location
  - Initials avatar in place of photo
  - Partially masked tags and note text
- Tags search, category summary, unique count, and frequency analysis
- Export masked local data:
  - JSON
  - TXT report
  - Copy masked report text

---

## Valid Dummy Test Number

Use this local test number to unlock the dashboard:

`6287899863104`

If unmatched, app shows:

`NO MATCH FOUND — .`

---

## Photo File Placement

Primary expected path:

`~/Downloads/aneu-mayasari.png`

Fallback path:

`./assets/aneu-mayasari.png`

If image is missing, app generates a local initials placeholder (`AM`).

---

## Note: Cara Menjalankan GUI (Terminal / Kali Linux)

### Opsi cepat (tanpa venv)

```bash
cd /home/zazouim/Desktop/zazouim-osint
pip install -r requirements.txt
python3 main.py
```

### Opsi direkomendasikan (pakai virtual environment)

```bash
cd /home/zazouim/Desktop/zazouim-osint
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

### Validasi saat GUI terbuka

- App akan tampil di **phone gate** lebih dulu.
- Nomor dummy valid untuk unlock dashboard:
  - `6287899863104`
  - juga menerima format: `+6287899863104` dan `087899863104` (dinormalisasi lokal).

### Troubleshooting cepat

- Jika error `ModuleNotFoundError: PySide6`, jalankan ulang:

  ```bash
  pip install -r requirements.txt
  ```

- Pastikan command dijalankan dari folder project:

  `/home/zazouim/Desktop/zazouim-osint`

---

## Install & Run (Kali Linux) - Minimal

```bash
cd /home/zazouim/Desktop/zazouim-osint
pip install -r requirements.txt
python3 main.py
```

---

## Project Structure

```text
zazouim-osint/
  main.py
  requirements.txt
  README.md
  data/
    dataset.py
  utils/
    privacy.py
    tags.py
    export.py
    phone.py
  ui/
    main_window.py
    phone_gate.py
    sidebar.py
    dashboard_page.py
    profile_page.py
    tags_page.py
    privacy_page.py
    about_page.py
  assets/
    README_PLACE_IMAGE_HERE.txt
```

---

## Why Local-Only?

This app is intentionally designed for controlled, educational UI simulation and consent-based local analysis.  
It never opens network requests and only compares user input against one local dummy record.

---

## Ethical Use Warning

This tool is for educational, defensive, and consent-based local dataset analysis only.  
Do not use it for harassment, stalking, doxxing, illegal data processing, exposing private individuals, or unauthorized investigation.

---

## Limitations

- Single local dummy profile and static local tag list
- No external lookup
- No scraping
- No API enrichment
- No tracking or geolocation
- No backend/database service
