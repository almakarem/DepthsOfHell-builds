# k11: his cape in the kneel, from 3/4 BEHIND (gideon-hoh-k11)

The cape's clearance at the shoulder line in the Hand of Heaven's kneel, seen from behind.

- Tree: `gideon-hoh-k11` @ 928dfdd5. The cape-ease code is 947fae6b plus dbfd35dd (CapeEase.held: a prayer held by his wipes still keys the cape).
- Renderer: D3D12 Forward+, guardian_fight in the field arena, phase 2, seed 52, zoom 6, centred on him (focus weight 1.0), no HUD.
- Steps: `wait=1.5; kneel=6; wait=1.0; quit=0.2`. Both takes are complete (546 frames, ending at their own quit step) with 0 script errors.
- BEFORE = the same tree with GIDEON_HOH_CAPE_EASE=0 (his springs as at k10). AFTER = the springs eased off in the kneel (k11).

| file | what |
|---|---|
| k11_back_f150-190_before_over_after.png | f150-190, every 6 frames plus f190, cropped round him. Top row BEFORE, bottom row AFTER. BEFORE: the springs whip the cape's hem up and through his legs and tear it open (f162-190). AFTER: it hangs from the shoulder line over both pauldrons, with nothing through the plate. |

Camera note: the kneel step turns him 3/4 FRONT to whatever camera there is (GideonHohFx.kneel_yaw). So for these two takes only, the take driver was patched locally to swing the camera 180 deg once he had turned. That turns his 3/4 front into a 3/4 back. The patch was restored after the takes and never committed. In this reversed view a gold haze runs from the hero toward the camera; it is not seen at the game's yaw.
