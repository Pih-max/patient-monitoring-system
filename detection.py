prev_hip = None

def detect_activity(landmarks):
    global prev_hip

    shoulder = landmarks[11]
    hip = landmarks[24]
    knee = landmarks[26]
    ankle = landmarks[28]

    if abs(shoulder.y - ankle.y) < 0.25:
        return "Fall Detected", "HIGH"

    if abs(shoulder.y - hip.y) < 0.05:
        return "Lying", "Medium"

    if hip.y > knee.y:
        return "Sitting", "Low"

    if hip.y < knee.y:
        return "Standing", "Low"

    if prev_hip:
        if abs(hip.y - prev_hip) > 0.02:
            prev_hip = hip.y
            return "Walking", "Low"

    prev_hip = hip.y
    return "Normal", "Low"