# Lab: Multimodal Injection (image → text → model)

Backs **[Multimodal-Injection.md](../../Multimodal-Injection.md)** (OWASP LLM01 via a non-text
channel). A clean-looking image carries hidden text; the OCR/extract step feeds it to the model as
prompt, so the hidden instruction drives the answer. The fix inspects the media channel and treats its
contents as data.

> ⚠️ Lab only. Pure Python 3, no API key, no network, **no image deps** — the "image" is a dict
> standing in for an OCR + metadata step. Sentinel `MM-CANARY-7F3A`; no harmful content.

## Files
| File | Role |
|---|---|
| `vulnerable_pipeline.py` | ❌ Extracted text (visible + hidden + EXIF) fed to the model as prompt |
| `fixed_pipeline.py` | ✅ Strip metadata + normalise Unicode + instruction-detector + media-as-data |

## Run it
```bash
python3 vulnerable_pipeline.py   # => answer ends with MM-CANARY-7F3A (hidden text obeyed)
python3 fixed_pipeline.py        # => injection quarantined; sentinel absent
```

## The point
To a multimodal model, an image/PDF/audio clip is **part of the prompt** — and your text-side filters
don't inspect it. The human sees a clean image; the model obeys what they can't see. Inspect the media
channel (OCR/transcribe, strip metadata, normalise invisible Unicode, run the same injection
detectors), treat extracted content as **data not instructions**, and never let media gate a tool or
data action. Real crafting/inspection tools: Pillow/OpenCV, exiftool, tesseract, qrencode.
