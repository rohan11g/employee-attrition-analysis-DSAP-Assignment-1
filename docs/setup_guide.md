# Setup Guide: Windows 11 + VS Code

Run all commands in the **VS Code terminal**: *Terminal → New Terminal* (it should show PowerShell). Make sure the terminal path is your project folder.

## 0. Prerequisites
- Install Python 3.10+ from https://www.python.org (tick **Add python.exe to PATH**).
- Install Git from https://git-scm.com.
- Install VS Code extensions **Python** and **Jupyter**.
- Check: `python --version` and `git --version`.

## 1. Open the project
Unzip the project, then in VS Code choose *File → Open Folder → employee-attrition-analysis*.

## 2. Create a virtual environment
```powershell
python -m venv venv
```
Creates an isolated Python environment in a folder named `venv` so project libraries don't mix with others.

## 3. Activate it
```powershell
.\venv\Scripts\Activate.ps1
```
You should see `(venv)` at the start of the prompt. If PowerShell blocks scripts, run once: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`, then retry.

## 4. Install dependencies
```powershell
python -m pip install --upgrade pip
pip install -r requirements.txt
```
Installs pandas, numpy, matplotlib, seaborn, tabulate and Jupyter.

## 5. Place the dataset
Download from https://www.kaggle.com/datasets/pavansubhasht/ibm-hr-analytics-attrition-dataset, unzip, and copy `WA_Fn-UseC_-HR-Employee-Attrition.csv` into the `data` folder.

## 6. Generate visualisations and findings (script)
```powershell
python src/eda.py
```
Creates PNG charts in `visuals/generated_eda_charts/` and `reports/eda_findings.md` with all real numbers.

## 7. Run the notebook
Open `notebooks/01_employee_attrition_eda.ipynb` in VS Code, click **Select Kernel → venv**, then **Run All**. Write your own observation in each *Observation* cell.

## 8. Complete the Dataset Report
Open `reports/eda_findings.md` and replace every **[FILL]** in `reports/dataset_report.md` with your real results.

## 9. Initialise Git
```powershell
git init
git add .
git commit -m "Initial commit: employee attrition problem definition and EDA"
git branch -M main
```
`git init` starts tracking the folder; `git add .` stages all files; `git commit` saves a snapshot. (First time only: `git config --global user.name "Your Name"` and `git config --global user.email "you@example.com"`.)

## 10. Push to GitHub
1. On github.com click **New repository**, name it `employee-attrition-analysis`, leave it empty (no README), create.
2. Copy its URL and run:
```powershell
git remote add origin https://github.com/<your-username>/employee-attrition-analysis.git
git push -u origin main
```
3. Open the repo in the browser and check that the Mermaid diagram and images render. Submit the repository link.

## Troubleshooting
- `python` not found → reinstall Python with PATH ticked, restart VS Code.
- `Dataset not found` → check file name and `data` folder.
- Missing library → confirm `(venv)` is active and rerun `pip install -r requirements.txt`.
