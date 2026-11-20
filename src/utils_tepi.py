"""Fungsi pendukung deteksi tepi dan segmentasi awal SIMUTEH."""
import cv2
import numpy as np

def tepi_acuan(mask):
    mask = (mask > 0).astype(np.uint8) * 255
    return cv2.morphologyEx(mask, cv2.MORPH_GRADIENT,
                            cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (3, 3)))

def skor_tepi(prediksi, acuan):
    p = (prediksi > 0)
    a = (acuan > 0)
    tp = np.count_nonzero(p & a)
    fp = np.count_nonzero(p & ~a)
    fn = np.count_nonzero(~p & a)
    presisi = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * presisi * recall / (presisi + recall) if presisi + recall else 0.0
    return presisi, recall, f1

def iou(prediksi, acuan):
    p, a = (prediksi > 0), (acuan > 0)
    gabung = np.count_nonzero(p | a)
    return np.count_nonzero(p & a) / gabung if gabung else 1.0

def mask_daun_awal(img_bgr):
    hsv = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2HSV)
    mask = cv2.inRange(hsv, np.array([20, 25, 20]), np.array([100, 255, 255]))
    k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (11, 11))
    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, k)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, labels, stats, _ = cv2.connectedComponentsWithStats((mask > 0).astype(np.uint8), 8)
    if n > 1:
        idx = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
        mask = (labels == idx).astype(np.uint8) * 255
    return mask

def bercak_awal(img_bgr, mask_daun, kanal=2, k=4.0):
    kanal_img = img_bgr[:, :, kanal].astype(np.float32)
    dalam = mask_daun > 0
    if not np.any(dalam):
        return np.zeros(mask_daun.shape, np.uint8)
    nilai = kanal_img[dalam]
    ambang = float(nilai.mean() + k * nilai.std())
    hasil = ((kanal_img > ambang) & dalam).astype(np.uint8) * 255
    return hasil
