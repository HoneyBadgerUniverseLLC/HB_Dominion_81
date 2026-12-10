# Development rules

- Keep the 1982 ZX81 and its working keyboard intact. No soldering,
  irreversible changes, flash writes, GAL programming or purchases without
  explicit owner approval.
- Native Z80 code owns commands, machine selection, job state and display.
  The gateway is a transport adapter, not a replacement computer.
- Start with an SD-loaded program. Preserve existing cartridge firmware.
- Do not assume a cartridge revision, pin orientation, voltage or RAM map.
- No arbitrary remote shell, remote flashing or unrestricted network access.
  Start with mock read-only status and explicitly allowlisted operations.
- Never store credentials, copied proprietary ROMs, or personal data in Git.
- Preserve upstream licenses and attribution. Do not import firmware or
  hardware designs until file-level licensing is established.
- Run make test; report actual emulator and hardware test results separately.
- Keep README concise and update docs/lab-notes.md with measured results.
