# Changelog

All notable changes to streamkit are listed here. The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and the project uses [Semantic Versioning](https://semver.org/).

## [0.1.0] - 2026-12-25

### Added

- Ingest URL parser for RTMP, RTMPS, SRT and SRTLA, with default ports and SRT `mode`/`latency`/`streamid` params.
- Log-safe masking of stream keys, SRT `streamid`/`passphrase` values and URL credentials.
- Bitrate presets (720p30 to 2160p60) with ingest ceiling warnings and 10% headroom.
- obs-websocket 5 Identify payload helper including the authentication string.
- BRB scene collection generator for OBS.
- `StreamWatchdog` state machine for stream drops and recovery.
- Local web dashboard (`streamkit dashboard`) with Stream, Ingests, Scene, Ingest Preview, Ingest Bitrate and Stream Keys pages. Responsive for desktop and mobile.
- GitHub setup: CI workflow, issue and pull request templates, contribution guide and code of conduct.

### Fixed

- `mask_ingest` now hides credentials in `user:password@host` URLs; before, they appeared in masked output.
