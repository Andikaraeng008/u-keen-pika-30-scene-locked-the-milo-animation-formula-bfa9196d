from pathlib import Path

ENTRY = (
    "LOCK BLOCK (paste verbatim every prompt): 'Milo, small chubby orange tabby cat, "
    "cream muzzle and belly, green eyes, nicked left ear, teal scarf, hand-painted 2D "
    "storybook, soft rain, indigo night, warm amber lantern light.' Workflow: Flux stills "
    "(seed 4217, 16:9) -> approve 4 keyframes -> Kling image-to-video 5s/scene, creativity "
    "0.3, camera slow push-in -> CapCut 24fps. Sound lock: same rain loop -18dB, lantern "
    "hum 220Hz, felt-piano motif in D major every scene. Scenes: 1 rainy street, Milo "
    "shakes off rain; 2 finds dim lantern under awning; 3 carries it through puddle alley, "
    "reflection locked; 4 lantern glow blooms, Milo curls beside it. Reject any frame where "
    "scarf/ear/eye colour changes; regenerate from approved keyframe, never from drifted clip."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
