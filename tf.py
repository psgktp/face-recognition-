import cv2
import face_recognition

cam = cv2.VideoCapture(0)

print("Look at the camera... Press Q to exit")

while True:
    ret, frame = cam.read()
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)

    faces = face_recognition.face_locations(rgb)

    if faces:
        enc = face_recognition.face_encodings(rgb, faces)[0]
        print("✅ Face detected & encoding generated")
        break

    cv2.imshow("Face Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cam.release()
cv2.destroyAllWindows()
