# youtube-agent-skill-repository

YouTube work for [Desert Crest LLC](https://www.desertcrestllc.com).

- `desert-crest-video/`: the finished 50-second promo (`desert-crest-video.mp4` for widescreen, `desert-crest-vertical.mp4` for Shorts and TikTok, and the 32-second captioned `desert-crest-instagram.mp4` with `instagram-cover.jpg` for Instagram Reels), the 36-second `pool-ideas-reel.mp4` with `pool-ideas-cover.jpg`, the promo's voice-over and music, and the script with the YouTube title, thumbnail text and description
- `desert-crest-video/source/`: the photos and scripts behind the video. Run `./build.sh wide`, `./build.sh vertical`, `./build.sh instagram` or `./build.sh pool` to rebuild a version.
- `youtube-agent-skill/`: an unmodified copy of [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) at commit `a2feb21` (MIT, see its `LICENSE`)

To install the skills, copy the `yt-*` folders from `youtube-agent-skill/skills/` into `~/.claude/skills/`.
