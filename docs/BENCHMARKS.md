# SiteSentinel Performance Notes

- Zero external imports keep CLI startup under typical Python cold-start overhead.
- Designed for single-pass file and stream inspection in CI.
