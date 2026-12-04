#!/usr/bin/env bash
# PostToolUse hook (Bash, git push): tell Ganesh when a chapter is fully revised.
# A chapter counts as fully revised when a pushed commit's subject starts "Ch N done:"
# (or the older "Ch N editorial revision into"). Each chapter is announced once.
# Channels: a line in the Claude Code transcript (always), a desktop notification
# (macOS, Linux, Windows), and a phone push through ntfy.sh if NTFY_TOPIC is set.

cat >/dev/null  # hook input on stdin is not needed
dir="${CLAUDE_PROJECT_DIR:-$(pwd)}"
git -C "$dir" rev-parse --git-dir >/dev/null 2>&1 || exit 0
state="$(git -C "$dir" rev-parse --absolute-git-dir)/chapters-notified"

done_list="$(git -C "$dir" log -200 --format=%s 2>/dev/null \
  | sed -nE 's/^Ch ([0-9]+) (done:|editorial revision into).*/\1/p' | sort -un)"

if [ ! -f "$state" ]; then
  # First run: remember what is already done, announce nothing old.
  printf '%s\n' $done_list >"$state"
  exit 0
fi

new=""
for n in $done_list; do
  grep -qx "$n" "$state" || { new="$new $n"; echo "$n" >>"$state"; }
done
new="${new# }"
[ -z "$new" ] && exit 0

case "$new" in *" "*) word="chapters" ;; *) word="chapter" ;; esac
msg="Second Serve: $word ${new// /, } fully revised and pushed."

if [ -n "$NTFY_TOPIC" ]; then
  curl -s --max-time 5 -H "Title: Second Serve" -d "$msg" "https://ntfy.sh/$NTFY_TOPIC" >/dev/null 2>&1
fi
if command -v osascript >/dev/null 2>&1; then
  osascript -e "display notification \"$msg\" with title \"Second Serve\"" >/dev/null 2>&1
elif command -v notify-send >/dev/null 2>&1; then
  notify-send "Second Serve" "$msg" >/dev/null 2>&1
elif command -v powershell.exe >/dev/null 2>&1; then
  powershell.exe -NoProfile -Command "Add-Type -AssemblyName System.Windows.Forms; \$n=New-Object System.Windows.Forms.NotifyIcon; \$n.Icon=[System.Drawing.SystemIcons]::Information; \$n.Visible=\$true; \$n.ShowBalloonTip(10000,'Second Serve','$msg','Info'); Start-Sleep 11; \$n.Dispose()" >/dev/null 2>&1 &
fi

printf '{"systemMessage":"%s"}\n' "$msg"
exit 0
