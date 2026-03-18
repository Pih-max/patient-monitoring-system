import cv2, mediapipe as mp, time
from backend.detection import detect_activity
from backend.database import save_activity

mp_pose = mp.solutions.pose
pose = mp_pose.Pose()

def process_video(path):
    cap = cv2.VideoCapture(path)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        res = pose.process(rgb)

        if res.pose_landmarks:
            activity, risk = detect_activity(res.pose_landmarks.landmark)
            save_activity(activity, risk)

        cv2.imshow("Video", frame)

        if cv2.waitKey(25) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()