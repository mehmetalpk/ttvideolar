# run_story.sh — Story partı için ses (tts, 1 kez) + render + sıkıştırma tek komut; kullanım: run_story.sh spec.json metin.txt voice_id cikti.mp4 (EL anahtarı /tmp/.el_key) — 30.11.2026
set -e
SPEC=$1; TXT=$2; VOICE=$3; OUT=$4; HERE=$(cd "$(dirname "$0")" && pwd); W=${OUT%.mp4}_calisma; mkdir -p "$W"
[ -f "$W/ses.mp3" ] || python3 "${TTS:-tools/uretici_en/lib/tts.py}" --voice "$VOICE" --text-file "$TXT" --out "$W/ses" --keyfile "${ELKEY:-/tmp/.el_key}"
NODE_PATH=$(npm root -g) python3 "$HERE/render_story.py" "$SPEC" "$W/ham.mp4" --audio "$W/ses.mp3" --align "$W/ses.align.json" --work "$W/w"
python3 "${PACK:-tools/uretici_en/lib/pack.py}" "$W/ham.mp4" "$OUT"
