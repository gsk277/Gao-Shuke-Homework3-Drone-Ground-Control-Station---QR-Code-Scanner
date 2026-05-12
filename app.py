import cv2
import time


class DroneControlStation:
    def __init__(self):
        self.cap = cv2.VideoCapture(0)
        self.qr_detector = cv2.QRCodeDetector()
        self.last_command = "Waiting for command..."
        self.last_command_time = None
        self.command_cooldown = 2.0

    def process_command(self, decoded_text):
        print(f"[DECODED] QR Code Content: {decoded_text}")

        if decoded_text == "start_flying":
            print("[INFO] Command received: Start flying!")
            self.last_command = "Flight Started"
            self.last_command_time = time.time()
        elif decoded_text == "stop_flying":
            print("[INFO] Command received: Stop flying!")
            self.last_command = "Flight Stopped"
            self.last_command_time = time.time()

    def draw_status_bar(self, frame):
        height, width = frame.shape[:2]
        status_bar_height = 40

        overlay = frame.copy()
        cv2.rectangle(overlay, (0, height - status_bar_height), (width, height), (0, 0, 0), -1)
        cv2.addWeighted(overlay, 0.6, frame, 0.4, 0, frame)

        status_text = f"Status: {self.last_command}"
        if self.last_command_time:
            elapsed = time.time() - self.last_command_time
            time_text = f" | Received: {elapsed:.1f}s ago"
            status_text += time_text

        cv2.putText(frame, status_text, (10, height - 12), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 2)

        title_text = "Drone Ground Control Station - QR Code Scanner"
        cv2.putText(frame, title_text, (10, 25), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)

    def run(self):
        if not self.cap.isOpened():
            print("[ERROR] Unable to open camera")
            return

        print("[INFO] Drone Ground Control Station started")
        print("[INFO] Press 'q' to exit")
        print("[INFO] Waiting for QR code scan...")

        while True:
            ret, frame = self.cap.read()
            if not ret:
                print("[ERROR] Unable to read camera frame")
                break

            decoded_text, points, _ = self.qr_detector.detectAndDecode(frame)

            if points is not None and len(points) > 0:
                pts = points.astype(int)
                for i in range(len(pts)):
                    pt1 = tuple(pts[i])
                    pt2 = tuple(pts[(i + 1) % len(pts)])
                    cv2.line(frame, pt1, pt2, (0, 255, 0), 3)

                if decoded_text:
                    self.process_command(decoded_text)

                    center_x = int(pts[:, 0].mean())
                    center_y = int(pts[:, 1].mean())
                    label_y = center_y - 10 if center_y > 30 else center_y + 20

                    cv2.putText(frame, decoded_text, (center_x - 60, label_y),
                                cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)

            self.draw_status_bar(frame)

            cv2.imshow("Drone Ground Control Station", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        self.cap.release()
        cv2.destroyAllWindows()
        print("[INFO] Program exited")


if __name__ == "__main__":
    station = DroneControlStation()
    station.run()
