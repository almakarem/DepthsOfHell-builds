# HoH's hammer throw at game speed (gf_wipes)

Game code: `gideon-fight-wipes` at `91e928b1`. The throw is his own move; this round changes nothing in it. Taken in hold q9.

## The take

- **Script:** `throw_take.tscn`, `--move=throw --f0=30 --f1=56 --catch=1 --after=30 --gsize=22`.
- **Camera:** the game's room zoom (gsize 22). The hammer stays in frame from release to the catch.
  - The earlier take at gsize 12 lost it off the frame from L015 to L060.
- **Frames:**
  - f030-f056 stepped (the wind-up and release, one frame each);
  - then live at 60 fps from the frame after the release to 30 frames after the catch.

## Numbers (from the take's log)

- Release: the flyer's first frame is exactly where the hammer is held (jump 0.000 m).
- Catch at L072: the flyer is gone, his catch clip is playing, and the hammer is in his hand at full size.
- 0 frames with the hammer neither in his hand nor flying, and 0 with it both.

## Files

- `throw_game_speed.mp4`: the whole frame at 60 fps.
- `throw_game_speed_2x.mp4`: the flight's area cropped and scaled 2x, at 60 fps.
- `throw_quarter_speed_2x.mp4`: the same 2x crop at a quarter speed (15 fps).
- `throw_strip.png`: the throw frame (f056s), then every 4th live frame out to L054, then every 2nd from L058 to the catch at L072, cropped round the flight.

## Seen in the take

- **Going out:** its wake trails behind it.
- **Coming home:** its wake is drawn in toward his hand and fades as it comes.
  - From L068 only small specks are left, out along its way, none over the hammer.
  - At L072 it is in his fist with no wake on it.
