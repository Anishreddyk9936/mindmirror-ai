def generate_score(emotion, voice_state, objects, eye_state):
    score = 100
    alerts = []

    # Emotion
    if emotion in ["fear", "sad"]:
        score -= 15
        alerts.append("Stress detected")

    # Voice
    if voice_state == "stressed":
        score -= 20
        alerts.append("Voice stress")

    # Eye tracking
    if eye_state == "looking_away":
        score -= 25
        alerts.append("Looking away frequently")

    # Objects
    if "cell phone" in objects:
        score -= 30
        alerts.append("Phone detected")

    if objects.count("person") > 1:
        score -= 40
        alerts.append("Multiple people")

    return max(score, 0), alerts