# Voice Input + Screenshots to Clipboard

**When to use:** at the very start of work, before you begin writing lots of prompts.
**What it does:** speeds you up 3–5×. Dictating by voice is faster, and screenshots give the agent context worth 1,000 words.
**Result:** voice input works on a hotkey + screenshots go straight to the clipboard.

## Part 1. Voice Input

Wispr Flow (best on the market, paid) — [wisprflow.ai](https://wisprflow.ai). Has a free trial.
Super Whisper (Mac) — [superwhisper.com](https://superwhisper.com).
Free fallback: Mac — System Settings → Keyboard → Dictation. Windows — `Win + H`.

### Prompt

```prompt
Help me install Wispr Flow (or Super Whisper, if I say so) on [Mac/Windows].

1. Give me the direct download link.
2. Explain in plain language what to do after downloading: where to drag it, which permissions to grant (microphone, accessibility).
3. Help me configure the hotkey: press once to start dictating, release to paste the text into the active window.
4. Give me a short checklist to verify everything works.

Go one step at a time. Wait for my replies.
```

**Verification:** open any text editor, press the hotkey, say "hello, mic check" — the text should appear.

## Part 2. Screenshot to Clipboard

The screenshot should go **straight** to the clipboard (not the Desktop). Then `Ctrl/Cmd + V` into the Google Antigravity chat.

### 🍎 Mac

`Cmd + Shift + Ctrl + 4` — area screenshot to clipboard.

If that's awkward, remap it:
1. System Settings → Keyboard → Keyboard Shortcuts → Screenshots
2. "Copy picture of selected area to the clipboard"
3. Click and press your own shortcut

### 🪟 Windows

`Win + Shift + S` — Snipping Tool. Select an area — it's in the clipboard.

**Verification:** take a screenshot → open Google Antigravity chat → `Ctrl/Cmd + V` → it should appear in the chat.
