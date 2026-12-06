# Best AI Video Formula for Animation

[![make.fun competition](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![make.fun rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/izuen/ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![make.fun reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/izuen/ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: prompt template, workflow, tool chain and settings that hold one character, one sound and one look across every scene.

Entry (468 chars): "FORMULA: lock one reference sheet (front, side, back) + fixed seed + one prompt prefix for every scene. TEMPLATE: 'Same character, {action}, {setting}, {lighting}, cinematic, 24fps, consistent style'. WORKFLOW: storyboard 6 shots, generate keyframes, interpolate, upscale, colour grade. SOUND: one voice model + one music bed, normalised to -14 LUFS. SETTINGS: 16:9, 24fps, CFG 7, 30 steps. Change only {action} and {setting}; never the prefix, the seed, or the voice."

`main.py` validates the line (1–1000 characters, single line) and writes it to `/output/entry.txt`.

## License

MIT. See [LICENSE](LICENSE).
