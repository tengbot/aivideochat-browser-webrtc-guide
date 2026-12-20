# AIVideoChat Browser WebRTC & Live Vision Guide

Open-source technical guide and zero-dependency HTTP readiness probe for [AI Video Chat (No Login, No Card, No Sub)](https://aivideochat.im/), a browser-native 1-on-1 live AI video chat and voice conversation studio built for Chrome, Safari (iOS 16.4+), and Edge with no app install.

## Core Entry Points (7 Verified Canonical Pages)

| Entry Point | Link | Best For |
| --- | --- | --- |
| **AIVideoChat Home** | [AI Video Chat (No Login, No Card, No Sub)](https://aivideochat.im/) | Overview of live AI partners (Mia, Yuna, Sophie, Elena, Aria, and Lucas), optional camera vision, and pay-as-you-go call pricing (`6 cr/min`). |
| **AI Video Chat Studio** | [AIVideoChat — Interactive AI Character Studio](https://aivideochat.im/ai-video-chat) | Face-to-face browser video chat starting with a `$0` voice preview and optional camera vision. |
| **AI Omegle Alternative** | [Omegle alternative no login](https://aivideochat.im/ai-omegle-alternative) | Skip stranger roulette: [random AI video chat](https://aivideochat.im/ai-omegle-alternative) with SFW live AI hosts, no sign-up required for initial preview, and webcam off by default. |
| **50 AI Companions Plaza** | [AI video chat no sign-up — 50 AI Companions Plaza](https://aivideochat.im/ai-companions) | Filter 50 SFW companions by vibe, gender, or region for free daily voice/text turns before trying live video hosts. |
| **1-on-1 AI Video Call** | [AIVideoChat — Live 1-on-1 Voice & Video Calls](https://aivideochat.im/ai-video-call) | Full-duplex live calls directly in your browser for language practice, rehearsals, and creative brainstorming. |
| **Voice Warm-Up & Preview** | [AI Video Call Preview (No Login, No Card, No Sub)](https://aivideochat.im/ai-video-call-free) | `$0` Voice Warm-Up (`3` turns, no sign-in) across 15 looping AI hosts before starting a paid session. *(Note: legacy `/free-ai-girlfriend-no-sign-up` permanently `301`-redirects here — link directly to this canonical URL.)* |
| **Opt-In Camera Vision Guide** | [AIVideoChat — Live Camera Vision Call Guide](https://aivideochat.im/ai-that-can-see-you-through-camera) | Complete setup & privacy walkthrough for talking to an AI that can see you through your camera in Chrome or Safari (off by default, never stored). |

## Single-Page Product Summary (3-No Baseline)

Start directly in your browser at https://aivideochat.im/ — no sign-up · no credit card · one-time packs (no monthly subscription).

- **Product**: AIVideoChat (`https://aivideochat.im/`) — browser-native 1-on-1 live AI video chat and voice calls.
- **No App Install**: Runs in Chrome, Safari (iOS 16.4+), and Edge with zero downloads.
- **Camera Privacy (Off by Default)**: Camera vision is strictly opt-in and never stored; microphone-only voice calls work with your camera completely off.
- **Transparent Pay-As-You-Go Pricing**: No forced monthly subscription. Live 1-on-1 video calls run at `6 cr/min`; the `$9.90` one-time pack gives `16+` minutes of live video calls.
- **SFW Scope**: SFW-compliant interactive browser experience.

## Browser WebRTC & Camera Vision Troubleshooting Checklist

| Symptom | Most Likely Cause | Fix |
| --- | --- | --- |
| Silent greeting / no audio | Mobile autoplay lock (`AudioContext` suspended) | Tap the primary call button or mute/unmute toggle once; disable iOS Low Power Mode. |
| Robotic or clipped mic input | Bluetooth HFP/SCO narrowband mode | Switch to wired headphones or built-in laptop mic + speakers with browser AEC. |
| Mic permission prompt blocked | Site setting stuck on `Block` | Chrome/Edge: address bar icon -> `Microphone: Allow`. Safari: `Settings -> Safari -> Microphone -> Allow`. |
| Optional camera won't start | Another tab/app holds webcam lock | Close Zoom/Meet/OBS tabs holding the camera; reload `/ai-that-can-see-you-through-camera`. |
| High turn latency | NATed corporate VPN throttling UDP | Switch to Wi-Fi or 5G and close background WebGL-heavy tabs. |

## Camera Vision Safe Setup (3 Steps)

1. Open [AI Camera Vision Call (No Login, No Card, No Sub)](https://aivideochat.im/ai-that-can-see-you-through-camera) and confirm your mic works first in voice-only mode.
2. Toggle camera vision **on** only when you want real-time visual feedback (object critique, outfit check, desk demo, or language show-and-tell).
3. Toggle camera **off** anytime during the call; video frames are used strictly for live turn context and are not stored.

## Diagnostic CLI (`check_aivideochat_endpoints.py`)

Read-only, zero-dependency Python 3 script (stdlib only, `$0` API cost, no cookies) probing all 7 canonical `aivideochat.im` pages (including `/ai-omegle-alternative` and `/ai-companions`) plus verifying the `301` redirect from `/free-ai-girlfriend-no-sign-up` -> `/ai-video-call-free`.

```bash
python3 check_aivideochat_endpoints.py
# Or JSON output for CI / uptime monitors:
python3 check_aivideochat_endpoints.py --json
```

## License

MIT License — see [LICENSE](LICENSE).
