# Leonida V 1.0.6: release notes

Story mode only; never GTA Online.

Already on 1.0.x? Open Leonida → **Manage → Check for updates** (or `leonida self-update`).

## Download

- **`Leonida-V-Setup-1.0.6.exe`** (recommended): per-user install, no administrator rights. Windows SmartScreen may
  warn because the exe isn't code-signed: *More info → Run anyway*.
- `LeonidaV-1.0.6-win64.zip`: the same program, portable.
- `leonida-v-1.0.6.zip` + `Start-Leonida.bat`: the portable kit with its own Python.

## Fixed

- **A play test never closes your game.** If GTA V is already running, or you start it while the test prepares, it
  stops and leaves your game alone (`leonida playtest --close-game` closes it first).
- The free 2022 LWE release no longer passes for the paid Enhanced build, and Central Real-Life Traffic's Legacy
  package is refused on Enhanced.
- The Social Club message before a play test is a hint. Earlier versions wrongly said GTA can't start.

## New

- **Leonida Premium**: a pack of paid mods, one per job: Lively World Expansion, ChromatiX and the Jason + Lucia
  models, plus the tools they need. You buy each from its creator; Leonida ships none of them.
- **LWE for Enhanced installs by itself** (Low density, undoable).
- **RealityV**, **Los-Angeles Road Enhanced** and **CoreFX** as choices in the owner's pick. One graphics mod at a
  time. CoreFX uses its own installer, so Leonida can't undo it.

## Known limits

- **The new mods and Premium have not been tried in a game yet.** Their install steps are tested offline; none of the
  new packages names a game build.
- Story mode only. Before GTA Online, turn **Online-safe** on (*Manage*).
- The exe isn't code-signed yet, so Windows asks once (*More info → Run anyway*).

Full list of changes: `docs/CHANGELOG.md`.
