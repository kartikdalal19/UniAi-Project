# import cv2
# import numpy as np
# import random
# from PIL import Image
# import base64
# from io import BytesIO

# warm_colors = [
#     [255, 220, 150],
#     [255, 204, 153],
#     [255, 230, 200],
#     [250, 220, 180]
# ]

# def cartoonify_image(image_path):
#     img = cv2.cvtColor(cv2.imread(image_path), cv2.COLOR_BGR2RGB)

#     # Smoothing
#     smooth = cv2.bilateralFilter(img, d=15, sigmaColor=150, sigmaSpace=150)

#     # Edge detection
#     gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
#     edges = cv2.Canny(gray, 150, 200)
#     edges = cv2.dilate(edges, None, iterations=0)

#     # Color boost
#     hsv = cv2.cvtColor(smooth, cv2.COLOR_RGB2HSV).astype(np.float32)
#     hsv[..., 1] *= 1.4
#     hsv[..., 2] *= 1.15
#     hsv = np.clip(hsv, 0, 255).astype(np.uint8)
#     boosted_colors = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

#     # Original background
#     cartoon_orig_bg = boosted_colors.copy()
#     cartoon_orig_bg[edges != 0] = [0, 0, 0]

#     # Warm background
#     chosen_color = random.choice(warm_colors)
#     warm_bg = np.full(img.shape, chosen_color, dtype=np.uint8)

#     hsv_img = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
#     lower_gray = np.array([0, 0, 150])
#     upper_gray = np.array([180, 50, 255])
#     background_mask = cv2.inRange(hsv_img, lower_gray, upper_gray)
#     person_mask = cv2.bitwise_not(background_mask)

#     foreground = cv2.bitwise_and(boosted_colors, boosted_colors, mask=person_mask)
#     background = cv2.bitwise_and(warm_bg, warm_bg, mask=background_mask)
#     cartoon_warm_bg = cv2.add(foreground, background)
#     cartoon_warm_bg[edges != 0] = [0, 0, 0]

#     def img_to_base64(img_array):
#         pil_img = Image.fromarray(img_array)
#         buffer = BytesIO()
#         pil_img.save(buffer, format="PNG")
#         return base64.b64encode(buffer.getvalue()).decode("utf-8")

#     return {
#         "original_bg": img_to_base64(cartoon_orig_bg),
#         "warm_bg": img_to_base64(cartoon_warm_bg)
#     }




# # ml/img2img.py
# import cv2
# import numpy as np
# import random
# import os
# from PIL import Image

# warm_colors = [
#     [255, 220, 150],  # Light orange/yellow
#     [255, 204, 153],  # Peach
#     [255, 230, 200],  # Cream
#     [250, 220, 180]   # Beige
# ]

# def load_model():
#     # No heavy model here, but keeping function for consistency
#     print("✅ Image-to-Image cartoonify ready.")

# def process_images(upload_folder, result_folder, files):
#     os.makedirs(upload_folder, exist_ok=True)
#     os.makedirs(result_folder, exist_ok=True)
#     results = []

#     for file in files:
#         path = os.path.join(upload_folder, file.filename)
#         file.save(path)

#         img = cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

#         # Smoothing for anime-like effect
#         smooth = cv2.bilateralFilter(img, d=15, sigmaColor=150, sigmaSpace=150)

#         # Edge detection
#         gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
#         edges = cv2.Canny(gray, 150, 200)
#         edges = cv2.dilate(edges, None, iterations=0)

#         # Color boost
#         hsv = cv2.cvtColor(smooth, cv2.COLOR_RGB2HSV).astype(np.float32)
#         hsv[..., 1] *= 1.4
#         hsv[..., 2] *= 1.15
#         hsv = np.clip(hsv, 0, 255).astype(np.uint8)
#         boosted_colors = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

#         # Original background
#         cartoon_orig_bg = boosted_colors.copy()
#         cartoon_orig_bg[edges != 0] = [0, 0, 0]

#         # Warm background
#         chosen_color = random.choice(warm_colors)
#         warm_bg = np.full(img.shape, chosen_color, dtype=np.uint8)
#         hsv_img = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
#         lower_gray = np.array([0, 0, 150])
#         upper_gray = np.array([180, 50, 255])
#         background_mask = cv2.inRange(hsv_img, lower_gray, upper_gray)
#         person_mask = cv2.bitwise_not(background_mask)
#         foreground = cv2.bitwise_and(boosted_colors, boosted_colors, mask=person_mask)
#         background = cv2.bitwise_and(warm_bg, warm_bg, mask=background_mask)
#         cartoon_warm_bg = cv2.add(foreground, background)
#         cartoon_warm_bg[edges != 0] = [0, 0, 0]

#         # Save
#         result_path_orig = os.path.join(result_folder, f"cartoon_orig_{file.filename}")
#         result_path_warm = os.path.join(result_folder, f"cartoon_warm_{file.filename}")
#         Image.fromarray(cartoon_orig_bg).save(result_path_orig)
#         Image.fromarray(cartoon_warm_bg).save(result_path_warm)

#         results.append((file.filename, result_path_orig, result_path_warm))

#     return results









import cv2
import numpy as np
import random
import base64
from PIL import Image
import io

# Warm colors for background
warm_colors = [
    [255, 220, 150],
    [255, 204, 153],
    [255, 230, 200],
    [250, 220, 180]
]

def cartoonify(img):
    # 1. Strong smoothing
    smooth = cv2.bilateralFilter(img, d=15, sigmaColor=150, sigmaSpace=150)

    # 2. Edge detection
    gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
    edges = cv2.Canny(gray, 150, 200)
    edges = cv2.dilate(edges, None, iterations=0)

    # 3. Boost colors
    hsv = cv2.cvtColor(smooth, cv2.COLOR_RGB2HSV).astype(np.float32)
    hsv[..., 1] *= 1.4
    hsv[..., 2] *= 1.15
    hsv = np.clip(hsv, 0, 255).astype(np.uint8)
    boosted_colors = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

    # --- Original background ---
    orig_bg = boosted_colors.copy()
    orig_bg[edges != 0] = [0, 0, 0]

    # --- Warm background ---
    chosen_color = random.choice(warm_colors)
    warm_bg = np.full(img.shape, chosen_color, dtype=np.uint8)

    hsv_img = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
    lower_gray = np.array([0, 0, 150])
    upper_gray = np.array([180, 50, 255])
    background_mask = cv2.inRange(hsv_img, lower_gray, upper_gray)
    person_mask = cv2.bitwise_not(background_mask)

    foreground = cv2.bitwise_and(boosted_colors, boosted_colors, mask=person_mask)
    background = cv2.bitwise_and(warm_bg, warm_bg, mask=background_mask)
    warm_bg_img = cv2.add(foreground, background)
    warm_bg_img[edges != 0] = [0, 0, 0]

    return to_base64(orig_bg), to_base64(warm_bg_img)

def to_base64(img):
    pil_img = Image.fromarray(img)
    buf = io.BytesIO()
    pil_img.save(buf, format="PNG")
    return base64.b64encode(buf.getvalue()).decode("utf-8")
