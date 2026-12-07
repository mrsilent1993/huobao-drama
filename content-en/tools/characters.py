"""Fixed character and voice blocks for the time-travel POV channel. Paste-identical in every clip of every episode,
so Muse keeps the same face, outfit and voice. Change them only here.
"""

DAVE_LOOK = (
    "Dave: if a reference photo of Dave is attached, he is the SAME man as in it (same face, same age, same hair, same "
    "clothes); if no photo is attached, follow this description exactly: an ordinary American man around 30, light "
    "olive skin, messy dark-brown hair, short stubble, friendly tired eyes; ALWAYS the same modern outfit in every era: "
    "a faded red hooded sweatshirt with NO logo and NO text, grey jogger pants, dusty white sneakers, and a plain "
    "square red insulated delivery backpack with NO logo and NO text; he acts like a real person, a little overwhelmed, polite, self-deprecating, small natural reactions (a "
    "glance, a wince, a slow nod, a hopeful smile); no grinning, no winking, no exaggerated cartoon faces."
)
DAVE_VOICE = (
    "Voice: Dave = Dave's voice, IDENTICAL in every clip of every episode: a warm, slightly nasal male voice of a man "
    "around 30, mid pitch, General American accent, conversational and a little out of breath, dry self-deprecating "
    "humor; never shouting, never a radio voice, never a British accent, never a different man's voice."
)
NARRATOR_VOICE = (
    "Voice: Narrator = off-screen narrator, IDENTICAL in every episode: a deep calm male documentary voice, slow and "
    "clear, General American; nobody on screen moves their lips."
)
REF_RULE = (
    "Reference photo rule: use the attached photo of Dave ONLY for his face, hair, hoodie, joggers, sneakers and red "
    "backpack. Do NOT copy its background, pose, framing or light: place him inside THIS scene, doing what this "
    "prompt describes."
)
# Reference portrait to create once in Muse and attach to every clip where Dave appears.
DAVE_REF_PROMPT = (
    "Full-body reference photo of one man standing on plain light-grey studio background, front view, arms relaxed, "
    "neutral friendly expression, soft even light. " + DAVE_LOOK.split("follow this description exactly: ")[1] +
    " Realistic photograph, 9:16."
)

# Period characters: fictional, unnamed, described per episode in ep.py under "cast".
# Real historical people never speak and are only seen from behind or far away.

# TTS voices for the animatic only (Gemini prebuilt voices); Muse makes the real voices from the blocks above.
TTS = {"Dave": "Puck", "Narrator": "Charon", "Clockmaker": "Gacrux", "GPS": "Kore", "Nefer": "Orus", "Foreman": "Algenib"}
TTS_DEFAULT = "Orus"           # period characters
