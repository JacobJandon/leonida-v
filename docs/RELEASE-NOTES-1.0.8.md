# Leonida V 1.0.8: release notes

Story mode only; never GTA Online.

Already on 1.0.x? Open Leonida → **Manage → Check for updates** (or `leonida self-update`).

## Download

- **`Leonida-V-Setup-1.0.8.exe`** (recommended): per-user install, no administrator rights. Windows SmartScreen may
  warn because the exe isn't code-signed: *More info → Run anyway*.
- `LeonidaV-1.0.8-win64.zip`: the same program, portable.
- `leonida-v-1.0.8.zip` + `Start-Leonida.bat`: the portable kit with its own Python.

## Fixed (GTA V Enhanced)

- **Lively World Expansion installs by itself now.** Since 1.0.6 Leonida's safety scan blocked its package because of one
  script in it. That script was read and is accepted by its exact path and SHA-256; Leonida never runs it. A changed
  script, or any other program, is still blocked.

## Changed (GTA V Enhanced)

- **Showcase** uses Traffic V and the Los Angeles roads instead of All MP Vehicles and the FH6 roads (FH6 can still be
  ticked; it replaces them), and offers Lively World Expansion (paid) as an add-on.

## Known limits

- **The new combinations have not been tried in a game yet.** Their install steps and clashes are tested offline.
- Story mode only. Before GTA Online, turn **Online-safe** on (*Manage*).
- The exe isn't code-signed yet, so Windows asks once (*More info → Run anyway*).

Full list of changes: `docs/CHANGELOG.md`.
