# Pose fix v2: checks run before delivery (2026-10-13)

Files: `reset-challenge-built-around-your-body-pose-fix-{1254x1254,1122x1402,941x1672}.png`
Before/after preview: `reset-challenge-pose-fix-before-after-1x1.jpg`

## What changed in v2
- Watch arm now wraps tightly around the shin and pulls the knee to the chest.
- Arm 1 is planted on the mat behind the left hip (bangle on that wrist), deepening the twist.
- Extended foot made fully visible in front of the planted hand.
- Head, face and gaze are the original pixels.

## Automated checks (all passed)
- Output size equals the original for each file.
- Every logo and headline glyph pixel is identical to the original (0 changed pixels in all three).
- Edited image aligned to the original photo within 1.3 px (feature match on unchanged background).
- Per layout tone match on unchanged areas; mat tone inside vs outside the pasted zone within 3 levels.

## Visual checks (zoomed crops, all three sizes)
- Face and hair, hug hand (five fingers, ring, watch), planted hand (five fingers, bangle), both feet (toe count), mat edges continuous across every paste boundary, rug and wall seams, area where arm 1 used to be, area where the old planted hand used to be.

## Flaws found and fixed during this pass
- 4:5 and 9:16: ghost of old arm 1 beside the subline (text protection grabbed skin shadow; fixed).
- 4:5 and 9:16: mat edge jog at the paste boundary (model redrew the mat edge; mat edges now always original pixels).
- Ghost strip at the hips from a gap between paste regions (closed).
- Extended foot hidden behind the planted hand (inpainted back in).

## Elbow-hug variant (2026-10-13, later the same day)

Files: `reset-challenge-built-around-your-body-pose-fix-elbow-hug-{1254x1254,1122x1402,941x1672}.png`
Before/after: `reset-challenge-pose-fix-elbow-hug-before-after-1x1.jpg`

Same as v2, except the watch arm now hugs the way the original arm did: elbow bent sharply, crook of the elbow hooked around the front of the knee, forearm across the shin, hand relaxed on the far side. Planted hand, feet, legs, face, text and logo are unchanged from v2. All automated and visual checks above were re-run and passed (0 changed text pixels in all three sizes).

## v3 (2026-10-14): rebuilt from Karen's pose photo

Files: `reset-challenge-built-around-your-body-pose-fix-v3-{1254x1254,1122x1402,941x1672}.png`
Before/after: `reset-challenge-pose-fix-v3-before-after-4x5.jpg`

Started over. The figure was generated fresh into the empty room from three references: the identity reference, Karen's pose photo (mirrored to match the ad), and the room plate. Pose now matches the photo: shin nestled in the elbow of arm 2 with that hand gripping the thigh, arm 1 planted on the floor behind the hip, other leg folded flat, head turned left. Face and hair are generated for this pose (not the original pixels) and were checked against the identity reference.

Fixes for the flaws Karen circled in v2:
- Mat slice: every mat edge is now either the original pixels or aligned column by column to the original (residual 0 to 1 px). The paste never crosses a mat edge on the right side.
- Hand: regenerated with the pose photo as the guide; five fingers on each hand verified in zoom.
- A sliver of the old foot that lay below the square crop in the 4:5 and 9:16 is covered with rug texture from the same image.

Checks re-run: sizes match, 0 changed text or logo pixels in all three, tone matched per layout on background only, zoomed crops of face, both hands, both feet, every mat edge and seam inspected in all three sizes.

## v4 (2026-10-14): square only

File: `reset-challenge-built-around-your-body-pose-fix-v4-1254x1254.png` (before/after: `reset-challenge-pose-fix-v4-before-after-1x1.jpg`)

Built from v3's body position. Changes: her face and hair are the original photo's pixels, placed on the new neck; skin colour across the body matched to the original photo's skin (measured in LAB); figure scaled up 10 percent about a point on the mat so the planted hand stays on the mat and the right foot stays inside the frame; the generated head was removed before the original was placed.

Confirmed in zoomed crops: head, two arms, two hands (fingers visible, thumb of the planted hand tucked naturally), two legs, two feet with toes inside the frame, watch, bangle, necklace, earrings. Mat: all edges are the original pixels; the edge under the right foot continues straight. Shadow: soft contact shadow under the hips, thighs and feet, falling on the mat, consistent with the window light from the right. Text and logo: 0 changed pixels.
