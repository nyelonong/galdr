# Tools for a film

These tools made the 69-second film in the README of [senpai](https://github.com/nyelonong/senpai) in December 2026. None of them charged for each use. Check that each one still exists before you plan with it, and ask me before you download one.

| Need | Tool | What we know |
|---|---|---|
| Picture of a character | the image tool that you have | Ask for one plain background, then cut the figure out. Make each face and pose once and use it again. |
| Storyboard and rough film | one HTML page, recorded with Chrome | The fastest way to judge the story. The final film keeps its timing. |
| Shots in 3D | JavaScript for the scene, [Bloodshot](https://github.com/anomalyco/bloodshot) for the path tracing | Works on a Mac with Apple silicon and on Linux. |
| Speech balloons and product screens | flat pictures, put on the clip after the render | A new word needs no new render. |
| Proof that things touch | a script that measures the gap at each contact | The eye misses a gap of a few pixels. |
| Cut, sound and file sizes | `ffmpeg` | Keep one master in 1080p. Make each smaller version from it. |
| Music | [Pixabay](https://pixabay.com/music/) | Free, with its own licence. Write down the title, the maker and the licence. |

If the film needs no depth, stay with the HTML page. It is cheaper than a render, and it can look good.

## Bloodshot

- It is young, and each version can break the last one. Write down the version that you used.
- It has a skill for agents in `skills/bloodshot`. Read that skill, not the source.
- We kept the scene in JavaScript. A small Blood program read it and drew it.
- Render one picture first, then the shot of step 3, then all shots.
- One shot of 2 to 4 seconds took 1 to 5 minutes and about 2.2 GB of memory. This was at 1080p with 96 samples and the denoiser, on an Apple M5 with 24 GB.
- Render 12 poses for each second and show each one twice. It halves the time and looks like paper that moves by hand.
- Render one shot at a time, with `nice`, so that the computer stays usable.

## Where people see the film

- GitHub plays a film in a README only after you upload it on the site. The first frame is the cover, so start with a picture that people understand.
- X and Threads take the 1080p file.
