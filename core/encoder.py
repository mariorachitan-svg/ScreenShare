import cv2


def encode_frame(frame):

    success, encoded = cv2.imencode(
        ".jpg",
        frame
    )

    if success:
        return encoded.tobytes()

    return None
