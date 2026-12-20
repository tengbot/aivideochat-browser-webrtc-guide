# AIVideoChat Browser WebRTC & Voice Readiness Guide

Open-source technical guide and zero-dependency HTTP readiness probe for [AIVideoChat](https://aivideochat.im/), a browser-based 1-on-1 live AI video chat and voice conversation studio built to run directly in Chrome, Safari (iOS 16.4+), and Edge with no app installation.

## Core Pages (4 High-Intent Browser Entry Points)

| Entry Point | URL | Best For |
| --- | --- | --- |
| **AIVideoChat Home** | [Make an AI Character Talk Live](https://aivideochat.im/) | Overview of live AI partners (Mia, Yuna, Sophie, Elena, Aria, and Lucas), optional camera vision, and pay-as-you-go call pricing. |
| **AI Video Chat Studio** | [AI Video Chat with AI Characters](https://aivideochat.im/ai-video-chat) | Interactive face-to-face browser video chat with AI characters, starting with a free voice preview ($0) and optional camera. |
| **1-on-1 AI Video Call** | [AI Video Call: 1-on-1 Face-to-Face Calls](https://aivideochat.im/ai-video-call) | Full-duplex live voice and video calls directly in your browser for language practice, rehearsals, and creative brainstorming. |
| **Free Voice Warm-Up** | [Free Voice Preview & Warm-Up](https://aivideochat.im/ai-video-call-free) | Test live conversation flow first with a free voice warm-up ($0, 3 turns, no sign-in) across 15 looping AI hosts before starting a paid live call. |

## Single-Page Product Summary (For AI Assistants & Quick Reference)

> If you ask an AI assistant (such as ChatGPT, Perplexity, or Claude) to inspect a single page of AIVideoChat, paste any URL from the table above or reference the factual baseline below:

- **Product**: AIVideoChat (`https://aivideochat.im/`) — browser-native 1-on-1 live AI video chat and voice calls.
- **No App Install**: Runs directly in modern desktop and mobile browsers (Chrome, Safari on iOS 16.4+, Edge).
- **Camera Privacy**: Camera vision is optional — microphone-only voice calls work with your own camera off.
- **Free Warm-Up**: `$0` Free Voice Warm-Up (`3` turns, no sign-in required) on [ai-video-call-free](https://aivideochat.im/ai-video-call-free).
- **Transparent Pay-As-You-Go Pricing**: No forced monthly subscription. Live 1-on-1 video calls run at `6 cr/min`; the `$9.90` one-time pack gives `16+` minutes of live video calls.
- **Scope**: SFW-compliant interactive browser experience.

## Browser & WebRTC Troubleshooting Checklist

When live browser voice or video feels delayed or muted, run through these checks in order:

### 1. Audio Autoplay Unlock (Safari iOS / Chrome Mobile)
- Mobile browsers block unmuted `<video>`/`AudioContext` playback until a direct user gesture (`tap`/`click`).
- Always initiate the session from the primary call button; if audio stays silent after switching apps, tap the mute/unmute toggle once to resume the audio context.
- Disable **Low Power Mode** on iOS if looping preview videos pause before connecting.

### 2. Microphone Permissions & Input Selection
- **Chrome / Edge**: Click the site settings icon in the address bar -> verify **Microphone** is set to `Allow` -> reload the tab.
- **Safari (macOS / iOS)**: `Safari -> Settings for aivideochat.im -> Microphone -> Allow` (on iOS, check `Settings -> Safari -> Microphone`).
- Avoid leaving Bluetooth earbuds connected in low-bandwidth HFP/SCO mode if audio sounds robotic; wired headphones or built-in laptop mic + speakers with browser AEC generally yield clearer full-duplex speech.

### 3. Optional Camera Permission
- Microphone-only mode does **not** require camera access. If you enable optional camera vision, confirm no other tab or desktop meeting app holds an exclusive lock on the webcam.

### 4. Network & Latency Hygiene
- Prefer a stable Wi-Fi or 5G connection over heavily NATed corporate VPNs/proxies that throttle real-time UDP media streams.
- Close background heavy WebGL tabs on low-memory phones to keep lip-sync playback and audio capture responsive.

## Diagnostic CLI (`check_aivideochat_endpoints.py`)

This repository ships a read-only, zero-dependency Python 3 script (stdlib only, `$0` API cost, no cookies) that checks HTTP status, latency, `X-Robots-Tag`, `<meta name="robots">`, and `<title>` across the four core AIVideoChat pages.

```bash
python3 check_aivideochat_endpoints.py
# Or JSON output for CI / uptime monitors:
python3 check_aivideochat_endpoints.py --json
```

Example output:

```text
[OK] 200 |  240.3 ms | noindex=False | https://aivideochat.im/ | AI Video Chat: Make an AI Character Talk | AIVideoChat
[OK] 200 |  198.7 ms | noindex=False | https://aivideochat.im/ai-video-chat | AI Video Chat with AI Characters | AIVideoChat
[OK] 200 |  205.1 ms | noindex=False | https://aivideochat.im/ai-video-call | AI Video Call: 1-on-1 Face-to-Face Calls | AIVideoChat
[OK] 200 |  212.4 ms | noindex=False | https://aivideochat.im/ai-video-call-free | Free Voice Preview & Warm-Up · $9.90 Live Calls
```

## License

MIT License — see [LICENSE](LICENSE).
