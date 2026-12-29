# How to add or fix an `.lrc` file

**English** · [Русский](CONTRIBUTING.md)

This repository accepts synchronized lyrics for [RustCloud](https://github.com/rustcloud-app/RustCloud). One file corresponds to one track identified by its numeric SoundCloud `track_id`.

## File requirements

1. **Path and name**: `tracks/<track_id>.lrc`.
   Digits only (positive ID with no leading zeros). Do not put track titles or artist names in the filename.
2. **Encoding**: `UTF-8`, non-empty file.
3. **Timestamps**: `[MM:SS.xx]` or `[MM:SS.xxx]`, where `SS` is between `00` and `59`.
   ```lrc
   [00:08.20] First line
   [00:12.50] Second line
   ```
   Metadata lines (`[ar:...]`, `[ti:...]`, `[al:...]`, `[by:...]`, `[offset:...]`, `[length:...]`) are allowed.
4. **Accuracy**: timestamps must match the exact SoundCloud upload. Slowed, sped up, live, and remix versions require separate `track_id` entries.
5. **Clean text**: no site watermarks or unrelated lyrics.

## Option 1: via Issue (from RustCloud)

Best if you do not want to use git.

1. Open the LRC editor inside RustCloud and adjust timestamps.
2. Click **"В базу LRC"**. The `.lrc` is copied to your clipboard and an Issue form opens with the `track_id` filled in.
3. Paste the content into the `.lrc` body field.
4. Note the source in the comment field (manual timing, `lrclib.net`, `GigaAM`, or `whisper.cpp`).
5. Submit the Issue. A maintainer will add the file to `tracks/` after review.

## Option 2: via Pull Request

Best for adding multiple files or editing existing lines.

1. Fork `rustcloud-app/lyrics`.
2. Create a branch, e.g. `lrc-123456789`.
3. Add or update `tracks/<track_id>.lrc`.
4. **Do not edit `index.json` manually**: GitHub Actions rebuilds it automatically after merge to `main`.
5. Run the local validator before committing:
   ```bash
   python scripts/validate_lrc.py
   ```
   It must print `OK: ... .lrc files validated` and exit `0`.
6. Open a Pull Request including:
   - the SoundCloud track link;
   - the lyrics source (manual / `lrclib.net` / transcription model);
   - what changed if updating an existing file.

## Common CI errors

| Error | Cause | Fix |
| --- | --- | --- |
| `filename must be a positive numeric SoundCloud track_id` | Letters, spaces, or leading zero in filename | Rename to `tracks/<id>.lrc` |
| `invalid UTF-8` | Saved as `cp1251` or `UTF-16` | Re-save as `UTF-8` |
| `malformed tag` | Line starts with `[` but is not valid `[MM:SS.xx]` or allowed metadata | Fix brackets or time format |
| `seconds out of range` | Seconds value is `>= 60` | Roll extra minutes into `MM` |
