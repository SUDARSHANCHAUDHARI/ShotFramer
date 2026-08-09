# ShotFramer

Frames raw simulator screenshots to the exact App Store canvas sizes (6.9" 1290×2796, 6.5" 1242×2688),
so App Store Connect accepts the upload. Requires Pillow.

```bash
python3 shot_framer.py <input_dir> [--out DIR] [--bg "#ffffff"] [--fill]
```
- Each image → scaled onto a solid background canvas at the required size.
- `fit` (default) letterboxes; `--fill` scales to cover + center-crops.
- Output: `<out>/6.9/` and `<out>/6.5/`.

Part of the pipeline: **SimShooter → ShotFramer → PlayAssetKit**. Clears the pending iOS-screenshots task.
