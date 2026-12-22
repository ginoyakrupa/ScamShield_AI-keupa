# ScamShield AI
Website kholta j safe % ane fraud % batavtu AI software (Python + Flask + Chrome extension).

## Step by step (Windows)
1. python.org thi Python install karo. **Add Python to PATH** tick karo.
2. Zip par right click > Extract All.
3. VS Code > File > Open Folder > jema `app.py` dekhay e folder.
4. Terminal > New Terminal:
   - `python -m pip install -r requirements.txt`
   - `python app.py`
5. `Running on http://127.0.0.1:5000` aave etle Chrome ma e address kholo.
6. Chrome > `chrome://extensions` > Developer mode ON > Load unpacked > `extension` folder.
7. Puzzle icon > ScamShield AI > Pin. Koi site kholo ane icon par click karo.

## Auto start
`Win + R` > `shell:startup` > `START.bat` nu shortcut tya muko.

## GitHub
github.com > New repository > **Public** > Add file > Upload files > badhi files ane folders drag karo > Commit.

## Problem aave to
- `requirements.txt` not found: khotu folder khulyu chhe (step 3).
- Popup ma "Server band chhe": `python app.py` chalu karo.
- Code badlya pachhi: `chrome://extensions` ma reload dabavo.

## Files
`detector.py` AI model, `app.py` backend, `static/` website, `extension/` Chrome, `dataset.csv` data,
`make_report.py` report

## Note
`dataset.csv` synthetic (banavelo) demo data chhe, etle accuracy real nathi.
Real data: phishing URL dataset `url,label` (1 = scam) format ma muko. Result guarantee nathi.
