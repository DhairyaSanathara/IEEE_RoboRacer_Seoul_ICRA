# Report 3 source: Vehicle Development Dossier (Car1 test mule to Car2 race chassis)

Built 12 Dec 2026 for the IEEE RoboRacer ICRA 2027 team, from the Research 3 brief and a full sweep of the team Drive folder.

- `Report3.html` = head.html + body1.html + body2.html + body3.html (edit the parts, then concatenate)
- `scripts/figs.py` draws the six figures into `fig/` (needs matplotlib, Carlito font)
- `scripts/pdf.js` prints the PDF with Playwright Chromium (Letter, header/footer); needs Noto Serif and Carlito fonts
- `research-notes/` = raw notes from the Drive sweep (car_1, car_2 + Research docs) and the market / BFMC repo research, with source URLs

Rebuild:
```
cat head.html body1.html body2.html body3.html > Report3.html
python3 scripts/figs.py   # paths inside point at /tmp/r3/build/fig; adjust
node scripts/pdf.js       # paths inside point at /tmp/r3/build; adjust
```
