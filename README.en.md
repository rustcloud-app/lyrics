# RustCloud LRC Database

**English** · [Русский](README.md)

Public repository of synchronized `.lrc` lyrics for [RustCloud](https://github.com/rustcloud-app/RustCloud).

Files are keyed by numeric SoundCloud `track_id` rather than title, preventing mismatches with remixes, slowed edits, or reuploads.

## Structure

- `tracks/<track_id>.lrc`: UTF-8 file with `[MM:SS.xx]` timestamps.
- `index.json`: list of all track IDs, rebuilt automatically by GitHub Actions on push to `main`.
- `scripts/validate_lrc.py`: checks filenames, encoding, empty files, and timestamp format.

RustCloud fetches files directly from:
`https://raw.githubusercontent.com/rustcloud-app/lyrics/main/tracks/{track_id}.lrc`

If no match is found, the app falls back to `lrclib.net` and then NetEase.

## Contributing

See [CONTRIBUTING.en.md](CONTRIBUTING.en.md) for the checklist, Pull Request rules, and CI error guide.

Quick summary:
1. Click **"В базу LRC"** inside the RustCloud LRC editor. The `.lrc` content is copied to your clipboard and your browser opens a prefilled Issue with the `track_id`.
2. Or open a Pull Request adding `tracks/<track_id>.lrc` manually (do not edit `index.json`).

Example timestamped lines:

```lrc
[00:12.40] First line
[00:16.80] Second line
```

`scripts/validate_lrc.py` runs automatically on every PR and checks that:
- the filename is digits only and ends with `.lrc`;
- the file is non-empty and valid UTF-8;
- every timestamp matches `[MM:SS.xx]` or `[MM:SS.xxx]` with `SS < 60`.
