# VBA / Office Scripts (optional)

This folder is intentionally **empty of macros**.

Portfolio models prefer:

- Live worksheet formulas (black)
- `LET` / `LAMBDA` patterns on `LambdaLib` sheets (Microsoft 365)
- Python under `scripts/fetch/` and `scripts/build/` for data prep and antithetic MC

Paste-in VBA is optional for GoalSeek loops or Solver drivers (Griffiths cookbook). If you add `.bas` modules here, document:

1. Which model workbook they target  
2. Citation key  
3. That macros require desktop Excel with macros enabled  

Do not ship password-locked or obfuscated VBA.
