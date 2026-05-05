def parse(text):
    thought = ""
    action = ""

    lines = text.split("\n")

    collecting_thought = False

    for line in lines:
        l = line.strip()

        if l.lower().startswith("thought"):
            collecting_thought = True
            thought = l.split(":", 1)[-1].strip()
            continue

        if l.lower().startswith("action"):
            collecting_thought = False
            action = l.split(":", 1)[-1].strip()
            continue

        if collecting_thought:
            thought += " " + l

    # 兜底
    if not action:
        action = "finish"

    if not thought:
        thought = text.strip()

    return thought, action