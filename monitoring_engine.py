import cv2, mediapipe as mp, time
from backend.detection import detect_activity
from backend.database import save_activity

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

def run_monitoring():
    cap = cv2.VideoCapture(0)
    last_save = 0

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res = pose.process(rgb)

        activity, risk = "Normal", "Low"

        if res.pose_landmarks:
            mp.solutions.drawing_utils.draw_landmarks(
                frame, res.pose_landmarks, mp_pose.POSE_CONNECTIONS)

            activity, risk = detect_activity(res.pose_landmarks.landmark)

        if time.time() - last_save > 5:
            save_activity(activity, risk)
            last_save = time.time()

        cv2.putText(frame, activity, (10,40),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,255,0), 2)

        cv2.imshow("Monitoring", frame)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()