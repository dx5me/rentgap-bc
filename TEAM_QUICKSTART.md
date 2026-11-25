# Team quick-start (read this first!)

You don't need to be good at code to do your part. Follow these steps in order.
If anything goes wrong, copy the **whole** red error message and send it to DX5.

## Who owns what

| Person | Your file | Your job |
|---|---|---|
| **DX5** | `clean_data.py`, `app.py`, `charts.py`, `housing.ipynb` | Data, website, final merge |
| **Question 1 person** | `task1.ipynb` | Run it, understand it, write the Question 1 answer |
| **Question 2 person** | `task2.ipynb` | Run it, understand it, write the Question 2 answer |
| **Presentation person** | Slides, `README.md` | Slides, speaker script, README, rehearsal |

**Golden rule: only edit your own file.** Never edit `clean_data.py` or anything in `data/`. If you think something there is wrong, tell DX5.

---

## Step 1: Accept the GitHub invite
Check your email for the invite from DX5 and click **Accept**. (Make a free GitHub account first if you don't have one.)

## Step 2: Install the tools (skip what you already have)
- **VS Code**: code.visualstudio.com
- **Python 3.10 or newer**: python.org
- **Git**: Mac has it already (if asked, click Install). Windows: git-scm.com
- In VS Code, install the **Python** and **Jupyter** extensions (left bar, the 4-squares icon).

## Step 3: Get the project onto your computer
1. VS Code → **Source Control** icon (left bar) → **Clone Repository**.
2. Paste the repo link DX5 sends you. Sign in to GitHub if asked.
3. Save it in your Documents folder. Click **Open** when VS Code asks.

## Step 4: Build your toolbox (one time)
Open **Terminal → New Terminal** in VS Code and run these, one line at a time.

**Mac:**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt ipykernel
```

**Windows:**
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt ipykernel
```

✅ Your terminal line now starts with `(.venv)`. Every time you open a new terminal, run the middle line again.

Then: **Cmd/Ctrl + Shift + P** → **Python: Select Interpreter** → pick the one with `.venv`.

## Step 5: Check the data engine works

```
python test_clean_data.py
```

✅ Seven green ticks and "All good, safe to drive!"

## Step 6: Open YOUR notebook and run it
1. Open `task1.ipynb` or `task2.ipynb`, whichever is yours.
2. Top right: **Select Kernel** → pick the `.venv` one.
3. Click **Run All**.
4. Read each cell. Every step has a 🧒 explanation and ✅ numbers to check.

Don't rename these variables, because the checker looks for them:
- Question 1: `high`, `underserved`
- Question 2: `groups`

You CAN change chart colours and titles, and add cells.

## Step 7: Write your answer
The last cell has a sentence with `___` blanks. Replace every `___` with your answer, using the numbers and charts above it.

## Step 8: The inspection (are you ready to merge?)

```
python check_ready.py task1.ipynb
```
(or `task2.ipynb`)

- 🟢 **READY TO MERGE**: go to Step 9.
- 🔴 **NOT READY**: fix each ❌ line it shows, then run it again.

## Step 9: Send it to the team
1. **Source Control** icon → type a short message like "Question 1 done" → **Commit**.
2. Click **Sync Changes** (this uploads it to GitHub).
3. Text DX5: "Question 1 ready" (or Question 2).

## Every time you work on it
1. **Pull first**: Source Control → ⋯ → **Pull** (gets everyone's latest work).
2. Work on your file.
3. **Commit + Sync** when something works.
