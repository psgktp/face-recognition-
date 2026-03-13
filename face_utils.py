import cv2
import face_recognition
import numpy as np

def capture_face_encoding(window_title="Capture Face"):
    cam = cv2.VideoCapture(0)
    cv2.namedWindow(window_title, cv2.WINDOW_NORMAL)

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb)

        cv2.imshow(window_title, frame)

        if locations:
            encoding = face_recognition.face_encodings(rgb, locations)[0]
            cam.release()
            cv2.destroyAllWindows()
            return encoding.tolist()

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cam.release()
    cv2.destroyAllWindows()
    return None


def verify_face(stored_encoding, tolerance=0.6):
    cam = cv2.VideoCapture(0)
    cv2.namedWindow("Face Verification", cv2.WINDOW_NORMAL)

    while True:
        ret, frame = cam.read()
        if not ret:
            continue

        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        locations = face_recognition.face_locations(rgb)

        cv2.imshow("Face Verification", frame)

        if locations:
            live_encoding = face_recognition.face_encodings(rgb, locations)[0]

            distance = face_recognition.face_distance(
                [np.array(stored_encoding)],
                np.array(live_encoding)
            )[0]

            cam.release()
            cv2.destroyAllWindows()
            return distance < tolerance

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cam.release()
    cv2.destroyAllWindows()
    return False
