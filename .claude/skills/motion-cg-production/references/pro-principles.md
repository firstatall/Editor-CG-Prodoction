# What the pros teach (and how it maps to our pipeline)

No reliable public ranking of "most-followed motion designers" exists (follower counts move constantly; lists online are curated, not measured). These five are among the most followed and most cited teachers/artists in motion design and were chosen for reach and influence. Figures are from the cited sources and may be out of date.

| Who | Reach (source) | Core teaching |
|---|---|---|
| **Andrew Kramer** — Video Copilot | Founder of Video Copilot, "arguably one of the most popular visual effects artists in the business" (Adobe blog) | Learn by making; 25 s of really good original work beats a generic reel; detail and sustained effort over shortcuts (PremiumBeat keynote takeaways, Digital Production interview) |
| **Ben Marriott** | 700,000+ YouTube subscribers (Envato interview) | Animation serves the design and the story above all; process and workflow; visual hierarchy and sound design matter as much as the move |
| **Jake Bartlett** — Jake in Motion | 325,000+ students taught (jakeinmotion.com) | The classic animation principles applied to motion design; realistic movement |
| **Beeple** (Mike Winkelmann) | Everydays — a new render every day for 10+ years (80.lv, Vice) | Volume and consistency; don't overthink "is it good"; the finished piece is a by-product of learning |
| **School of Motion / Joey Korenman** | The largest online motion design school; hosts the Kramer and Beeple interviews | Easing and the graph editor are the first upgrade; blocking → splining → polish |

## The craft rules they converge on

1. **Easing is the biggest single upgrade.** Smooth S-curves, no abrupt velocity changes, no linear motion. Two artists with the same keyframes get different quality from the curves alone. → our `E.*` easings, spline camera, odometer counters.
2. **Workflow order: block → spline → polish.** Key poses first (style frames / stills), then curves (draft render), then overlap, follow-through and detail (master). → workflow steps 3-4.
3. **Follow-through and overlap** are the most overlooked principles: parts settle at slightly different times. → stagger by a beat; secondary elements lag the primary by 2-4 frames.
4. **Anticipation**: a small counter-move before a big one prepares the eye.
5. **Restraint = cinematic.** "Cinematic means elegant, not flashy." One or two fonts, consistent alignment, titles matched to the grade.
6. **Story first.** Every effect has to say something in the script; an effect that does not serve the line is cut.
7. **Make it real**: grain, light wrap, colour matched to the footage it sits on, motion blur. CG that sits too clean on top of footage reads as amateur.
8. **Sound sells motion** (Marriott): even when audio is not our deliverable, leave clean hit points (a clear landing frame) for the sound designer and list them in the README.

## Sources

- Adobe blog, "Visual effects: the framework for modern movies" (Andrew Kramer) — https://blog.adobe.com/en/publish/2017/07/11/visual-effects-the-framework-for-modern-movies
- PremiumBeat, "5 Takeaways from Andrew Kramer's AE World Keynote" — https://www.premiumbeat.com/blog/5-takeaways-from-andrew-kramers-ae-world-keynote/
- Digital Production, "Video Copilot live on Tour" — https://digitalproduction.com/2019/03/10/video-copilot-live-on-tour-talking-with-andrew-kramer/
- Envato, "How to Master Motion Design with Ben Marriott" — https://elements.envato.com/learn/ben-marriott
- Jake in Motion, About — https://www.jakeinmotion.com/about
- 80.lv, "The Art of Beeple: Creating Something New Every Day for a Decade" — https://80.lv/articles/the-art-of-beeple-creating-something-new-every-day-for-a-decade
- Motionographer, "Zero Day process and Q&A" (Beeple) — https://motionographer.com/2015/09/23/zero-day-process-and-qa
- Lottiefiles, "Easing Editor" — https://lottiefiles.com/blog/working-with-lottie-animations/easing-editor-give-your-animations-the-flow-they-deserve
