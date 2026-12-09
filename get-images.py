#!/usr/bin/env python3
"""Сваля снимките на HomeTED в същата папка като index.html (плоска структура).
Стартиране:  python get-images.py     (Windows:  py get-images.py)
След това качете всички .jpg файлове в същото GitHub хранилище до index.html.
Снимките на Кристиян: запишете ги като ted-kristiyan.jpg (по желание)."""
import os, sys, urllib.request

IMAGES = {
    'ted-h1.jpg': 'https://home-ted.com/uploads/project_images/img_68c17028c8d521.58161179.jpg',
    'ted-h2.jpg': 'https://home-ted.com/uploads/project_images/img_68c17028ca6106.22082156.jpg',
    'ted-h3.jpg': 'https://home-ted.com/uploads/project_images/img_693aee01e729f9.01533432.jpg',
    'ted-h4.jpg': 'https://home-ted.com/uploads/project_images/img_68c1700d9ba522.40649040.jpg',
    'ted-s1.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6ImQ4N2UwZWRhLTgxNGQtNGQ3Ni04MzAzLWI1MTYwMGExMTlmNSIsImltZyI6ImY1OTU0Yzc1LTQxZjMtNGZjNC1hMGVjLWI1MTYwMGExMzY4MS5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s2.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6IjcyMTUzOTQ1LWQyMmQtNDMzZi05NTZhLWI1MTYwMDk3YzNjMiIsImltZyI6Ijc3ODA4NGQyLWIwOGItNGQ4OS1iNTY2LWI1MTYwMDk3YzUwMS5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s3.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6IjA5N2ZhMmQ3LWU4N2MtNDcwNS04MDFiLWI1MTQwMGZmMTA3MCIsImltZyI6ImVlYTJmYjViLWM4NWUtNGRmNi1iNGFhLWI1MTQwMGZmMTE3Yi5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s4.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6ImIzYmNkN2E4LWE5Y2QtNDg5Ny1iNTk2LWI1MTQwMDg1MzU0MSIsImltZyI6IjAxNjFmMmM0LTI5MTctNGFhZC04OWU2LWI1MTQwMDg1MzY3Yi5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s5.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6IjcyMDc5ZGY3LWUwYjktNGQyMC1hZjA2LWI1MGYwMDhhZWU3YSIsImltZyI6IjdmMzIzMTA1LTcxZjQtNDU3ZC05NWI0LWI1MGYwMDhhZWZkNS5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s6.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6IjI0NTA2ODY3LTQ1MGUtNGQ1YS04NzBjLWI1MGIwMDgyZjRhMCIsImltZyI6IjA0ZTU0M2YzLTk5MTctNGQ2Yi04OTJiLWI1MGIwMDgyZjVlNC5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s7.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6ImFiNjcxZTAyLWU3NDQtNDQ1Ny04YWQ5LWI1MDgwMTE3OTYwNyIsImltZyI6ImJlMDM0ODBiLWRiYTAtNDkyZS1iZjVhLWI1MGEwMDg4MzUyNC5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-s8.jpg': 'https://home-ted.com/image.php?token=eyJpZCI6Ijg2NzQ1MjRlLWE3NTMtNDdhMC1hNWExLWI1MDEwMTJkN2U2OSIsImltZyI6ImYyZGNiMTBhLTllZGYtNDQxYy1hMjZiLWI1MDEwMTJkN2ZhMy5qcGciLCJhZ2VuY3kiOiJmYzUwODc5NS0yNjY0LTQxNGUtOWJhZC0zYTc5NDM5OTFkOTgifQ%3D%3D',
    'ted-daniel.jpg': 'https://home-ted.com/uploads/project_images/img_693abc44e23c73.15001464.jpg',
    'ted-evgeni.jpg': 'https://home-ted.com/uploads/project_images/img_693abc44e249b9.23343661.jpg',
    'ted-nikol.jpg': 'https://home-ted.com/uploads/project_images/img_6a8a0808060015.19352264.jpg',
    'ted-viktor.jpg': 'https://home-ted.com/uploads/project_images/img_6a8a0b7fde66d9.17622225.jpg',
    'ted-kristina.jpg': 'https://home-ted.com/uploads/project_images/img_6a8abb63949d63.54593994.jpg',
    'ted-veronika.jpg': 'https://home-ted.com/uploads/project_images/img_699a0769acb3a0.48236795.jpg',
}

here = os.path.dirname(os.path.abspath(__file__))
ok = 0
for name, url in IMAGES.items():
    path = os.path.join(here, name)
    if os.path.exists(path) and os.path.getsize(path) > 1000:
        print("има го  ", name); ok += 1; continue
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "Referer": "https://home-ted.com/"})
        with urllib.request.urlopen(req, timeout=30) as r, open(path, "wb") as f:
            f.write(r.read())
        print("свалена ", name); ok += 1
    except Exception as e:
        print("ГРЕШКА  ", name, e, file=sys.stderr)
print(f"Готово: {ok}/{len(IMAGES)} снимки.")
