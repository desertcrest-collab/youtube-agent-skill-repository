# youtube-agent-skill-repository

YouTube work for [Desert Crest LLC](https://www.desertcrestllc.com).

- `desert-crest-video/`: the finished 50-second promo, its voice-over and music, and the script with the YouTube title, thumbnail text and description
- `desert-crest-video/source/`: the photos and scripts behind the video. Run `./build.sh` to rebuild it.
- `youtube-agent-skill/`: an unmodified copy of [Jakeschincariol/youtube-agent-skill](https://github.com/Jakeschincariol/youtube-agent-skill) at commit `a2feb21` (MIT, see its `LICENSE`)

To install the skills, copy the `yt-*` folders from `youtube-agent-skill/skills/` into `~/.claude/skills/`.
