# Gideon HoH hammer trail: wake tail v4 (coming home)

- Tree: E:/armfix_work/gideon_hoh/port, branch gideon-hoh-port at bd9ae57e (v3 was dfdca30b).
- Renderer: Godot 4.7.2, D3D12 Forward+ (AMD RX 9070 XT), 1080x1080, fixed 60 fps. Game camera pitch 38, 8 m across, centre 720 crop, plus a close-up. Scene: AMSA package 1 pk_throw (grey floor, its own seed).
- Rows in each strip: BEFORE (shipped game), port v3, port v4; game camera first, then close-up.

## What changed in v4
- On its way home the hammer's wake rides it (as it does on the way out), so the trail follows it in. In v3 the return pieces stayed where they were laid, out of view.
- As the hammer nears him the whole trail fades out evenly over 4 frames (60 fps). The fade starts when the trail, as it will lie 8 frames later, would come within the 0.3 m outline guard. It is gone one frame before the catch and never pops off. The headless test checks every aim: no frame loses over 70% of its ink.
- The way out (release, f55-66) is unchanged from v3.

## Frames to look at
- hammer_release_f55-66_strip.png: the release (f58) and 8 frames in flight. v4 matches v3.
- hammer_return_f121-131_strip.png: its last frames into his fist. The trail has already faded before the hammer enters this crop, so it stops away from him with no pop. In the full view it shows from about 10 m out down to about 4.5 m.
- hammer_throw_v3_vs_v4_60fps.mp4 / _half_speed.mp4: v3 left, v4 right (close-up over game camera).
