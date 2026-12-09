# mkvoice_a.py <template evelyn_judged_voice.json> <aria events json> <out>
import json, sys, copy
src, evp, out = sys.argv[1], sys.argv[2], sys.argv[3]
L = json.load(open(src, encoding="utf-8"))
EV = json.load(open(evp, encoding="utf-8"))
def at(kind, clips):
    r = []
    for c in clips:
        ts = [e["t"] for e in EV.get("aria_" + c, {}).get("events", []) if e["e"] == kind]
        if ts:
            r.append("%s %s s" % (c, " / ".join("%.2f" % t for t in ts)))
    return ", ".join(r)
VID = "dzQWeDefynNuE5HIodlu"
FX = {"pitch": 1.04, "formant": "preserved", "chain": "chorus=0.6:0.8:40:0.3:0.25:2,aecho=0.8:0.6:120|240:0.25|0.15"}
af = "rubberband=pitch=1.04:formant=preserved,chorus=0.6:0.8:40:0.3:0.25:2,aecho=0.8:0.6:120|240:0.25|0.15"
d = {}
d["_comment"] = ("Request for ElevenLabs takes of Aria Nightshade, the Beguiling (aria; Depths of Hell, tripo-rigs-aria gate B): 2-3's Guardian, a succubus "
    "with bat wings, a spaded tail and clawed hands who lures souls and works illusions; no weapon (AMSA 2026-12-09: claws and magic only). "
    "A low, warm, amused voice, intimate and teasing, that turns cold and sharp when she strikes; never shrill. Prepared only: nothing was "
    "sent and no audio was generated. Settings are exactly what tools/voice/gen_voices.py and gen_efforts.py send; voice_fx is what they "
    "apply after, to be applied on import. She has NO recorded efforts (no assets/audio/vox_aria_*) and NO shouts (data/mobs.json minibosses.aria "
    "has no \"shouts\"): her clips' grunt/roar/breath/cry and cast moments are silent (data/guardian_events/aria.json keys them; "
    "data/guardian_sounds.json has no aria entry yet). She has only voice_aria_bark, voice_death_aria_back(_3) and voice_death_wake_aria_0..2. "
    "Voice: guardian_female, her own voice_fx (pitched up a touch, a chorus doubling her and a short echo: an illusion's voice).")
d["voice"] = "aria"
d["voice_id"] = VID
d["voice_id_from"] = "data/voice_cast.json voices.aria = \"=guardian_female\" -> guardian_female"
for k in ("model_id", "voice_settings", "voice_settings_note", "output_format"):
    d[k] = L[k]
d["request"] = copy.deepcopy(L["request"]); d["request"]["path"] = "/v1/text-to-speech/%s?output_format=mp3_44100_128" % VID
vf = copy.deepcopy(L["voice_fx"])
vf["source"] = "data/voice_fx.json voices.aria"; vf["settings"] = FX
vf["shout"]["script"] = "tools/voice/process_voices.py (process(line_id, 'aria'); gen_voices.py calls it for a Guardian)"
vf["shout"]["ffmpeg_af"] = af + ",loudnorm=I=-19:TP=-2:LRA=11"
vf["shout"]["ffmpeg"] = ("ffmpeg -y -loglevel error -i tools/voice/raw/<id>.mp3 -af \"%s,loudnorm=I=-19:TP=-2:LRA=11\" -ar 44100 -ac 1 "
                         "-c:a libmp3lame -b:a 128k assets/audio/voice_<id>.mp3" % af)
vf["effort"]["raw"] = "tools/voice/raw/vox_aria_<kind>_<n>.mp3"
vf["effort"]["ffmpeg_af"] = af
d["voice_fx"] = vf
d["after_import"] = ("Shouts: add data/mobs.json minibosses.aria.shouts.<key> (the key is the ability's id as Enemy._shout(a.id) looks it up: \"aria_kiss\", "
    "\"charm\", \"mirror\", \"aria_tail\", \"aria_gust\", \"aria_claws\", and enraged \"aria_masquerade\", \"aria_heartbreak\"; \"enrage\" for MiniBoss's "
    "enrage shout) with one line per take (the same text repeated) so tools/voice/voice_script.py lists ids _0.._2 and marks them recorded; "
    "Sfx.say_any() counts voice_<base>_0, _1 ... up to the first missing one, so the numbers must have no gap (the clip_events test checks every "
    "shout is recorded). The base drops the \"aria_\" prefix: voice_aria_shout_kiss_0, voice_aria_shout_charm_0, voice_aria_shout_claws_0. "
    "Efforts: then add data/guardian_sounds.json guardians.aria with kits [\"light\", \"voice\"] (her steps: gd_step_boot as Ravus, "
    "see foley) so her clips' grunt (claws' two rakes, the tail's lash, the gust's beat, hit), roar (aria_roar), breath (idle), "
    "cry (death) and the death's last_breath play her takes; keep \"cast\" silent unless her spells get their own sounds (foley). Godot re-import after.")
items = []
SH = [("aria_kiss", "A kiss for you, darling.", "aria_kiss (blown from her right fingers at her lips: rose bolts)"),
      ("charm", "Come closer. Closer...", "charm (both hands beckon, then draw you in)"),
      ("mirror", "Which one of me is real?", "mirror (wings wrapped round her, then flung open: her illusions)"),
      ("aria_tail", "Mind the tail, sweetling.", "aria_tail (the spaded tail coiled, then lashed across)"),
      ("aria_gust", "Off your feet!", "aria_gust (both wings beat down at you)"),
      ("aria_claws", "Let me hold you.", "aria_claws (two claw rakes, right then left)"),
      ("aria_masquerade", "Find me among my faces.", "aria_masquerade (enraged: her left hand drawn across her eyes like a mask, then flung wide)"),
      ("aria_heartbreak", "I'll keep your heart.", "aria_heartbreak (enraged: her right claw raised, then a heart crushed in it)"),
      ("enrage", "You were sweet. Now you bore me.", "her enrage (Enemy._shout('enrage'))")]
for key, text, used in SH:
    k2 = key.replace("aria_", "")
    base = "voice_aria_shout_" + k2
    items.append({"key": key, "base": base, "kind": "shout", "text": "[low, warm, teasing, a seductress's voice] " + text, "takes": 3,
                  "files": ["assets/audio/%s_%d.mp3" % (base, i) for i in range(3)], "existing": [], "used_by": used})
EF = [("grunt", [0.15, 0.8], -17, [
        "[a short sharp breath of effort, a claw slashing] Hah!",
        "[a quick hiss through her teeth, a vicious rake] Tsss!",
        "[a clipped feminine grunt, a lash of her tail] Hnn!",
        "[a breathy exhale with a laugh in it, a hard wingbeat] Hha!"],
       "grunt at " + at("grunt", ["claws", "tail", "gust", "hit"])),
      ("hurt", [0.15, 0.8], -17, [
        "[a sharp offended gasp, struck] Ah!",
        "[a pained hiss, angry] Hhssh!",
        "[a short winded cry] Uhh!"], "aria_hit (hit:grunt)"),
      ("roar", [0.9, 2.6], -14, [
        "[a furious inhuman shriek, a succubus enraged, wings spread] AAAAAHHHHH!",
        "[a rising hiss turning to a scream of rage] HHHAAAAAAAH!"],
       "roar at " + at("roar", ["roar"])),
      ("breath", [0.4, 1.6], -26, [
        "[one slow, amused breath out, almost a purr] Mmmhhh.",
        "[a soft sigh, bored and sultry] Haaahh."], "breath at " + at("breath", ["idle"])),
      ("death", [0.7, 2.2], -16, [
        "[a long cry breaking into a gasp, a seductress unmade] Aaaahhh... no...",
        "[a shocked broken scream fading away] Nnnaaahhh..."], "aria_death cry (death:grunt) at " + at("grunt", ["death"])),
      ("last_breath", [0.7, 2.2], -22, [
        "[one last soft breath out, fading to nothing] Hhhaaahhh..."], "aria_death (death:breath; none keyed yet)")]
for kind, secs, lv, texts, used in EF:
    for i, t in enumerate(texts):
        items.append({"key": kind, "base": "vox_aria_" + kind, "kind": "effort", "text": t, "takes": 1,
                      "files": ["assets/audio/vox_aria_%s_%d.wav" % (kind, i + 1)], "existing": [], "seconds": secs, "level_db": lv,
                      "used_by": used})
d["items"] = items
d["totals"] = {"takes": sum(i["takes"] for i in items), "characters": sum(i["takes"] * len(i["text"]) for i in items)}
d["gaps"] = {
 "_comment": "What aria lacks, against data/guardian_sounds.json (kits light/heavy/voice) and the moments in data/guardian_events/aria.json (tripo-rigs-aria gate B). Foley gaps are listed for the sound designer; this file asks only for the voice.",
 "voice": "everything: no vox_aria_* efforts (grunt, hurt, roar, breath, death, last_breath) and no shouts in mobs.json (only voice_aria_bark, voice_death_aria_back*, voice_death_wake_aria_*). She has no guardian_sounds.json entry yet, so her clip events play nothing guardian-specific.",
 "foley": [
  "steps: she walks in boots (her Tripo feet): Isaac's gd_step_boot would stand in; wanted gd_step_light_boot (4 takes, a light, quick boot on stone, quieter for the walk).",
  "claws: no claw sound exists; wanted gd_whoosh_claw (3 takes, a short airy swipe with a thin edge) for the claws' rakes (aria.json whoosh from handslot.r) and gd_claw_rake (2 takes, flesh-tearing scrape) for their hits.",
  "tail: wanted gd_whoosh_tail (2 takes, a whip-like crack of air) for aria_tail's lash (whoosh from spring_tail_c_4).",
  "wings: wanted gd_wing_flap (4 takes, a leathery bat-wing beat) for the gust's beat, the mirror's and masquerade's wings flung open and the roar (her cloth moments are her wing membranes: \"cloth\" from wing_hand.*), and gd_wing_fold (2 takes, a soft leathery rustle) for the death's collapse.",
  "spells: her casts (kiss, charm, mirror, gust, masquerade, heartbreak) use the stock cast sound; wanted gd_aria_kiss (a soft kiss with a shimmer), gd_aria_charm (a low sweet chime), gd_aria_mirror (a glassy shimmer) and gd_aria_heartbreak (a heartbeat cut off by a crack).",
  "death: a light body fall (gd_body_fall_light) fits; she drops nothing (no weapon)."]}
open(out, "w", encoding="utf-8").write(json.dumps(d, indent=1, ensure_ascii=False) + "\n")
print(d["totals"])
