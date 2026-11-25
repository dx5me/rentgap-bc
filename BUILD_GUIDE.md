# RentGap BC: Build Guide (car edition 🚗)

Step-by-step, from zero. Written for someone who has never really used Python.
Do the steps in order. Each step ends with a ✅ check: don't move on until it matches.

---

## The whole project as a car

| Car part | Our project | What it does |
|---|---|---|
| Fuel | `data/BC_Census_2016_data.csv` | The raw census numbers. We never edit this file. |
| Engine | `clean_data.py` | Turns raw fuel into clean power: short column names, tiny areas flagged, gap score. **Everything plugs into it.** |
| Pit-crew check | `test_clean_data.py` | Checks the engine still gives the right numbers. Run it after every engine change. |
| Test-track laps | `task1.ipynb`, `task2.ipynb` | Each notebook answers one task, step by step, with charts. |
| Gauges | `charts.py` | The interactive charts, shared by the notebook and the website. |
| Body + dashboard | `app.py` | The website people actually see. |
| Showroom car | `housing.ipynb` | The final notebook we hand in. |
| Parts list | `requirements.txt` | The list of toolboxes (libraries) the car needs. |
| Workshop | VS Code | Where you build and test. |
| Shared garage | GitHub | Where every saved version of the car lives, for the whole team. |

**The golden rule:** fuel → engine → everything else. If a number looks wrong anywhere, check the engine first.

---

## Part 1: Set up your workshop (one time, about 30 minutes)

### 1.1 Put the folder in the right place
1. Unzip `rentgap-bc.zip`.
2. Move the `rentgap-bc` folder to **Documents → COMP115** (make a `COMP115` folder if you don't have one).

### 1.2 Open it in VS Code
1. Open VS Code → **File → Open Folder…** → pick `rentgap-bc`.
2. If VS Code asks "Do you trust the authors?", click **Yes**.
3. Bottom-right, VS Code may suggest the **Python** and **Jupyter** extensions. Install both. (They're the special tools that let the workshop understand Python and notebooks.)

### 1.3 Check Python is installed
Open the terminal inside VS Code: **Terminal → New Terminal**. Type:

```
python3 --version
```

✅ You should see something like `Python 3.12.x`. Any 3.10 or newer is fine.
(If it says "command not found", install Python from python.org, then reopen VS Code.)

### 1.4 Make your private toolbox (a "virtual environment")
🧒 Think of it as a toolbox that belongs **only to this car**, so its tools never get mixed up with other projects' tools.

In the VS Code terminal, run these one at a time:

```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt ipykernel
```

- Line 1 builds the empty toolbox (a hidden folder called `.venv`).
- Line 2 opens it. Your terminal line now starts with `(.venv)`. **Every time you open a new terminal, run line 2 again.**
- Line 3 fills the toolbox with everything on the parts list. It takes a couple of minutes.

✅ Check: `python -c "import pandas, plotly, streamlit; print('ready')"` prints `ready`.

### 1.5 Tell VS Code to use the toolbox
Press **Cmd + Shift + P** → type **Python: Select Interpreter** → pick the one that mentions `.venv`.

---

## Part 2: Put it in the shared garage (GitHub)

### 2.1 Publish (DX5 does this once)
1. In VS Code, click the **Source Control** icon in the left bar (it looks like a branching line).
2. Click **Publish to GitHub**. Sign in to GitHub when the browser asks.
3. Choose **Publish to GitHub private repository**. Name it `rentgap-bc`.
4. When asked which files to include, keep everything ticked.

✅ Check: go to github.com → your repositories → `rentgap-bc` is there with all the files.

### 2.2 Add your teammates
On github.com: open the repo → **Settings → Collaborators → Add people** → add each teammate's GitHub username. They accept the email invite.

### 2.3 Teammates get their own copy
Send them `TEAM_QUICKSTART.md`: it's their step-by-step, written for non-coders.

Each teammate: VS Code → **Source Control → Clone Repository** → pick `rentgap-bc` → save it in Documents → COMP115. Then do Part 1 steps 1.4 and 1.5.
(Teammates who only write and present can also just read the notebooks on github.com, which shows them with all the charts.)

### 2.4 The daily garage routine (everyone)
| Git word | Car meaning | When |
|---|---|---|
| **Pull** | Bring the newest car home from the garage | Every time you **start** working |
| **Commit** | Take a save-point photo of your car, with a short note ("Added Chart B") | Every time something **works** |
| **Push** | Drive your saved car back to the shared garage | After you commit |

In VS Code: Source Control → **⋯ menu → Pull**. When done: type a note in the message box → **Commit** → **Sync Changes** (that pushes).

🧒 **Rule to avoid crashes:** one person per file at a time. Two people editing the same notebook at once is like two drivers grabbing one steering wheel.

---

## Part 3: Build it, step by step

### Step 1: Start the engine (`clean_data.py`)
In the terminal (with `(.venv)` showing):

```
python clean_data.py
```

✅ You should see:
- `Table size (rows, columns): (215, 13)`
- `8 small-sample areas`
- Top 3 gap areas: Sunshine Coast Rural 77, North Coquitlam 63, Kettle Valley 62
- B.C. medians: stress 40.5, help 11.0, rent 951, income 33131

🧒 **What just happened:** the engine poured in the fuel (read the CSV), gave the columns short names, switched on a warning light for the 8 tiny areas, ran its safety checks, and worked out the gap score. Open the file and read the comments: every step is explained.

### Step 2: Pit-crew check (`test_clean_data.py`)

```
python test_clean_data.py
```

✅ Seven green ticks and `All good, safe to drive!`
🧒 Run this **every time you change `clean_data.py`**. If a tick turns red, your change broke something. Undo it before going further.

### Step 3: Task 1 lap (`task1.ipynb`)
1. Open `task1.ipynb`. Top-right, click **Select Kernel** → pick the `.venv` one.
2. Click **Run All**.
3. Now read it cell by cell. Each cell has a 🧒 explanation, ✅ check values and 🧪 experiments to try.

✅ 18 high-stress areas · 5 below-median help · correlation 0.269 · Charts A and B saved in `outputs/`.

### Step 4: Task 2 lap (`task2.ipynb`)
Same routine: select kernel → Run All → read cell by cell.
✅ Region counts 42 · 41 · 33 · 44 · 47. Chart C and D saved.
The p-value is the Task 2 answer, so nobody gives it to you: you run it and P3 explains it in plain words.

### Step 5: The website (`app.py`)

```
streamlit run app.py
```

A browser tab opens with the dashboard. To stop it, click the terminal and press **Ctrl + C**.
⚠️ This file hasn't been run by Claude yet, so your first run is the real test. If you get an error, copy the **whole** red message and send it to Claude.

### Step 6: Put the website online (when Step 5 works)
1. Make sure everything is pushed to GitHub (Part 2.4).
2. Go to **share.streamlit.io** → sign in with GitHub → **Create app**.
3. Pick repo `rentgap-bc`, branch `main`, file `app.py` → **Deploy**.
4. Choose an address like `rentgap.streamlit.app`.

✅ The link opens your dashboard on your phone too. Free apps go to sleep when nobody uses them, so open it a few minutes before presenting.

### Step 7: Merge day (`housing.ipynb`)
**First, inspect both notebooks.** Pull, then run:

```
python check_ready.py task1.ipynb
python check_ready.py task2.ipynb
```

Only merge a notebook that says 🟢 **READY TO MERGE**. Then copy the finished cells from both task notebooks into the matching sections, paste in P2's and P3's written answers, then **Restart → Run All**.
✅ It runs top to bottom with zero errors. That's the file we submit.

---

## Part 4: How to test like a pro (critical thinking)

These are the habits that separate "it runs" from "it's right".

1. **Calibrate the speedometer (check values).** Every ✅ number in this guide was tested. If yours differs, the bug is in your code, not the data. Never change a number to make it match.
2. **Cold-start test.** A car that only starts when it's already warm is broken. Before you push a notebook, click **Restart** then **Run All**. If it only works when you run cells in a special order, it's broken.
3. **One change at a time.** A mechanic swaps one part, then test-drives. Change one thing, run it, check it. Change three things at once and you won't know which one broke it.
4. **Read the warning light from the bottom.** A Python error is a long red message. The **last line** says what's wrong (`KeyError: 'stres'` = you typed a column name wrong). The lines above it say where.
5. **Open the hood.** When confused, print things: `df.head()`, `df.shape`, `len(high)`, `high.columns`. Look before you guess.
6. **Check one by hand.** Pick one area (Sunshine Coast Rural: 51.8% stress, 4.6% help) and confirm it shows up where it should in every table and chart.
7. **Crash-test from other angles (sensitivity).** Does the conclusion survive if you use 50 renters instead of 100 as the "tiny area" cut-off? Or if you leave out the Downtown Eastside? If the answer flips, that's a finding: say it honestly.
8. **Argue against yourself.** Before writing a conclusion, ask: "What would someone who disagrees say?" For example: high stress in Shaughnessy doesn't mean low income. Answer that objection in the write-up.
9. **Save before the boss fight.** Commit before trying anything risky. If it goes wrong, you can go back to the save point.
10. **Explain it to a rubber duck.** Explain a cell out loud to a teammate (or a duck). The moment you can't, that's the line to ask Claude about.

---

## Part 5: When it breaks (common warning lights)

| Error (last line) | What it means in car terms | Fix |
|---|---|---|
| `ModuleNotFoundError: No module named 'pandas'` | The toolbox isn't open, or the tool was never put in it | Run `source .venv/bin/activate`, or pick the `.venv` kernel/interpreter |
| `FileNotFoundError: ... BC_Census_2016_data.csv` | You're driving from the wrong garage | Open the `rentgap-bc` folder itself in VS Code, not a folder above it |
| `KeyError: 'stress'` | Asking for a part with the wrong name | Check spelling, and make sure you loaded with `load_clean_data()` |
| `NameError: name 'df' is not defined` | You skipped a step on the track | Restart and Run All from the top |
| `AssertionError: Expected 215 areas` | The engine's safety tripwire caught bad fuel | Someone changed the CSV. Get the original back from GitHub |

---

## Part 6: How to ask Claude for help (copy these)

- "Explain this cell line by line like I'm 10, using car examples: [paste code]"
- "I got this error. Explain what it means and how to fix it: [paste the whole error]"
- "My number is ___ but the guide says ___. Here's my code: [paste]. What's different?"
- "Quiz me with one easy question about this code so I know I get it."
