# khmer-personal-trainer-video-ad

An 18-second vertical (1080x1920) video ad for a personal trainer in Cambodia. Khmer text first, English second, for Facebook, TikTok and Instagram.

| Path | What it is |
|---|---|
| `output/` | The finished ad, thumbnail and storyboard |
| `caption.txt` | Post caption |
| `media/` | The two AI-animated clips, the AI-edited stills they came from, and the AI music |
| `scripts/` | Everything needed to rebuild the ad |
| `fonts/` | Anton and Kantumruy Pro (SIL Open Font License) |
| `originals/` | Raw footage and unedited photos. **Not in git**, kept private |

## Change the end card

Set `NAME`, `CONTACT` and `PRICE` at the top of `scripts/render.py`, then run:

```bash
bash scripts/cut.sh            # needs originals/footage.mp4
python3 scripts/render.py      # writes output/trainer-ad.mp4
python3 scripts/thumbnail.py   # writes output/thumbnail.jpg
```

Needs ffmpeg, and Python with Pillow built with Raqm, which shapes the Khmer text.
`CONTACT` replaces the "MESSAGE ME NOW" line.

The two smiling scenes are AI-generated, so turn on the AI-content label when posting.
