import cv2
import mss
import numpy as np
from paddleocr import PaddleOCR

from system import interruptible_sleep

SCREENSHOTS_FOLDER_PATH = "src/data/screenshots/"
# SCREENSHOT_REGION = {"left": 886, "top": 840, "width": 120, "height": 25} # INFO: Work button base
SCREENSHOT_REGION = {"left": 886, "top": 789, "width": 120, "height": 25} # INFO: Work button with effects
POLL_INTERVAL_SECONDS = 0.2

OCR = PaddleOCR(
            lang="fr",
            ocr_version="PP-OCRv3",
            enable_mkldnn=False,
            use_doc_orientation_classify=False,
            use_doc_unwarping=False,
            use_textline_orientation=False,
        )

SCT = mss.MSS()

def take_screen_zone(zone: dict[str, int]=SCREENSHOT_REGION) -> np.ndarray:
    """Take screenshot of a zone and return cv2 array image"""

    # screenshot = SCT.grab(sct.monitors[1]) # INFO: to screen entire screen
    screenshot = SCT.grab(zone)
    image = cv2.cvtColor(np.asarray(screenshot), cv2.COLOR_BGRA2BGR)

    # INFO: To write image
    # SCREENSHOTS_PATH = SCREENSHOTS_FOLDER_PATH + f"test.png"
    # cv2.imwrite(SCREENSHOTS_PATH, image)

    # INFO: To open image
    # cv2.imshow("screenshot", image)
    # cv2.waitKey(0)
    return image


def predict_text(image: np.ndarray) -> list[str]:
    """Predict text on a cv2 array image"""
    results = OCR.predict(image)
    texts = [text for page in results for text in page["rec_texts"]]
    # INFO: ["rec_scores"] for confidence score
    return texts


def read_zone(zone: dict[str, int]=SCREENSHOT_REGION) -> list[str]:
    """ Read and predict text in zone (OneShot) Return text"""
    image = take_screen_zone(zone)
    texts = predict_text(image)
    return texts

def persistent_zone_text_prediction(zone: dict[str, int]=SCREENSHOT_REGION) -> None:
    previous_frame = None
    previous_texts = None

    while True:
        interruptible_sleep(POLL_INTERVAL_SECONDS)
        image = take_screen_zone(zone)

        if previous_frame is not None and np.array_equal(image, previous_frame):
            continue
        previous_frame = image

        texts = predict_text(image)

        if texts != previous_texts:
            print(texts)
            previous_texts = texts



def test_read_image() -> None:
    """Take screenshot of a zone and return cv2 array image"""

    # screenshot = SCT.grab(sct.monitors[1]) # INFO: to screen entire screen
    screenshot_path = SCREENSHOTS_FOLDER_PATH + "texte_salle_dc_texture.png"
    screenshot = cv2.imread(screenshot_path)

    gray = cv2.cvtColor(np.asarray(screenshot), cv2.COLOR_BGR2GRAY)

    # image = cv2.resize(np.asarray(screenshot), None, fx=2, fy=2, interpolation=cv2.INTER_LANCZOS4)
    # clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    # contraste = clahe.apply(gray)
    # tophat = cv2.morphologyEx(contraste, cv2.MORPH_TOPHAT, cv2.getStructuringElement(cv2.MORPH_RECT, (15,15)))
    # thresh = cv2.adaptiveThreshold(contraste, 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY_INV, 31, -8)
    # _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY_INV + cv2.THRESH_OTSU)
    # denoised = cv2.medianBlur(thresh, 3)
    # kernel = np.ones((2,2), np.uint8)
    # clean = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    print("V1")
    print(predict_text(np.asarray(screenshot)))



# EXECUTION
# interruptible_sleep(2)
# take_screen_zone(zone={'left': 999, 'top': 802, 'width': 39, 'height': 92})
# python -m src.services.ocr