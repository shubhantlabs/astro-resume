# ✨ Astro Resume

**Your stars. Your career score.** Candidates get an Astro Score from their birth chart and add it to their resume. Companies shortlist smarter with skill match + Astro Score + team compatibility.

Live MVP: https://shubhantlabs.github.io/astro-resume/

## Pricing
- Free basic Astro Score · Astro Resume report ₹199 · Premium ₹499
- Company plans from ₹999/month (waitlist open)

## Project Structure (human-readable, separated)
```
index.html            Home page
css/style.css         Styles (responsive: phone / tablet / desktop)
js/astro-data.js      Rashi, nakshatra and career-line data
js/main.js            Score calculator + company waitlist logic
images/               Images
app/models/           Candidate, Company (one file per table)
app/controllers/      One controller per resource
app/routes/           web.py (pages) + api.py (JSON API)
app/services/         Business services
database/schema.sql   Database tables
database/seeders/     Demo data
resources/views/      Page templates
tests/                Tests
run.py                Start the Python server
```

## Run locally
```bash
pip install -r requirements.txt
python run.py
```

Built by [Shubhant Labs](https://shubhantlabs.github.io).
