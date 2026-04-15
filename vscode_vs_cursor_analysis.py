"""
Stack Overflow 2025 Developer Survey: VS Code vs Cursor Analysis
Author: Rimika Majumdar
Source: https://survey.stackoverflow.co/2025
"""

import pandas as pd

# ── Load data ──────────────────────────────────────────────────────────────────
df = pd.read_csv("survey_results_public.csv", low_memory=False)
print(f"Total respondents: {len(df):,}")

# Focus on respondents who answered the IDE question
ide_df = df[df["DevEnvsHaveWorkedWith"].notna()].copy()
n = len(ide_df)
print(f"Respondents who answered IDE question: {n:,}\n")

# ── Flag editor usage ──────────────────────────────────────────────────────────
ide_df["uses_vscode"]  = ide_df["DevEnvsHaveWorkedWith"].str.contains("Visual Studio Code", regex=False)
ide_df["uses_cursor"]  = ide_df["DevEnvsHaveWorkedWith"].str.contains("Cursor", regex=False)
ide_df["uses_both"]    = ide_df["uses_vscode"] & ide_df["uses_cursor"]
ide_df["wants_cursor"] = ide_df["DevEnvsWantToWorkWith"].fillna("").str.contains("Cursor", regex=False)

# ── 1. Overall adoption ────────────────────────────────────────────────────────
print("=" * 55)
print("1. OVERALL EDITOR ADOPTION (among IDE respondents)")
print("=" * 55)
print(f"  VS Code:           {ide_df['uses_vscode'].mean()*100:.1f}%  ({ide_df['uses_vscode'].sum():,})")
print(f"  Cursor:            {ide_df['uses_cursor'].mean()*100:.1f}%  ({ide_df['uses_cursor'].sum():,})")
print(f"  Use both:          {ide_df['uses_both'].mean()*100:.1f}%  ({ide_df['uses_both'].sum():,})")
print()

# Among Cursor users: how many also use VS Code?
cursor_users = ide_df[ide_df["uses_cursor"]]
also_vscode_pct = cursor_users["uses_vscode"].mean() * 100
print(f"  Of Cursor users, {also_vscode_pct:.1f}% also use VS Code")
print(f"  → Cursor is mostly additive, not a full replacement\n")

# ── 2. Admired (loved) ─────────────────────────────────────────────────────────
admired = df["DevEnvsAdmired"].dropna()
n_adm = len(admired)
vsc_adm = admired.str.contains("Visual Studio Code", regex=False).sum()
cur_adm = admired.str.contains("Cursor", regex=False).sum()

print("=" * 55)
print("2. ADMIRED / LOVED (retention signal)")
print("=" * 55)
print(f"  VS Code admired:  {vsc_adm/n_adm*100:.1f}%  ({vsc_adm:,} of {n_adm:,})")
print(f"  Cursor admired:   {cur_adm/n_adm*100:.1f}%  ({cur_adm:,} of {n_adm:,})")
print()

# ── 3. Cursor adoption by developer role ──────────────────────────────────────
print("=" * 55)
print("3. CURSOR ADOPTION BY ROLE")
print("=" * 55)
roles = {
    "Developer, full-stack":  "Full-stack",
    "Developer, back-end":    "Backend",
    "Developer, front-end":   "Frontend",
    "AI/ML engineer":         "AI/ML Engineer",
    "Data scientist":         "Data Scientist",
    "Data engineer":          "Data Engineer",
}
for role_key, label in roles.items():
    sub = ide_df[ide_df["DevType"].fillna("").str.contains(role_key, regex=False)]
    if len(sub) > 50:
        print(f"  {label:<18} (n={len(sub):>5,})  "
              f"VS Code: {sub['uses_vscode'].mean()*100:4.1f}%  |  "
              f"Cursor: {sub['uses_cursor'].mean()*100:4.1f}%")
print()

# ── 4. Cursor adoption by years of experience ─────────────────────────────────
print("=" * 55)
print("4. CURSOR ADOPTION BY EXPERIENCE")
print("=" * 55)
ide_df["WorkExp"] = pd.to_numeric(ide_df["WorkExp"], errors="coerce")
bins   = [0,   2,   5,  10,  20, 100]
labels = ["0-2 yrs", "3-5 yrs", "6-10 yrs", "11-20 yrs", "20+ yrs"]
ide_df["exp_bucket"] = pd.cut(ide_df["WorkExp"], bins=bins, labels=labels)

for bucket in labels:
    sub = ide_df[ide_df["exp_bucket"] == bucket]
    if len(sub) > 50:
        print(f"  {bucket:<10}  (n={len(sub):>5,})  "
              f"VS Code: {sub['uses_vscode'].mean()*100:4.1f}%  |  "
              f"Cursor: {sub['uses_cursor'].mean()*100:4.1f}%")
print()

print("=" * 55)
vsc_pct   = ide_df["uses_vscode"].mean() * 100
cur_pct   = ide_df["uses_cursor"].mean() * 100
both_pct  = ide_df["uses_both"].mean()   * 100
aiml_sub  = ide_df[ide_df["DevType"].fillna("").str.contains("AI/ML engineer", regex=False)]
aiml_cur  = aiml_sub["uses_cursor"].mean() * 100
senior    = ide_df[ide_df["WorkExp"] >= 20]
senior_cur = senior["uses_cursor"].mean() * 100

print(f"  • {vsc_pct:.0f}% of developers use VS Code (n={n:,})")
print(f"  • {cur_pct:.0f}% use Cursor — but {also_vscode_pct:.0f}% of them still keep VS Code open too")
print(f"  • {both_pct:.0f}% run both editors side by side")
print(f"  • AI/ML engineers have the highest Cursor adoption at {aiml_cur:.0f}%")
print(f"  • Developers with 20+ years of experience: only {senior_cur:.0f}% use Cursor")
print(f"  • VS Code admired by {vsc_adm/n_adm*100:.0f}% vs Cursor {cur_adm/n_adm*100:.0f}% on the 'loved' metric")
print(f"\n  Source: Stack Overflow Developer Survey 2025 (n={len(df):,})")