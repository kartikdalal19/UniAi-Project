# from flask import Flask, render_template, request, send_file
# from diffusers import StableDiffusionImg2ImgPipeline
# import torch
# from PIL import Image
# import io

# app = Flask(__name__)

# # Load model (CPU or GPU)
# device = "cuda" if torch.cuda.is_available() else "cpu"
# pipe = StableDiffusionImg2ImgPipeline.from_pretrained(
#     "runwayml/stable-diffusion-v1-5",
#     torch_dtype=torch.float16 if device == "cuda" else torch.float32
# ).to(device)

# @app.route("/", methods=["GET", "POST"])
# def index():
#     if request.method == "POST":
#         prompt = request.form.get("prompt")
#         init_image_file = request.files["image"]

#         if not init_image_file:
#             return "No image uploaded", 400

#         init_image = Image.open(init_image_file).convert("RGB")
#         init_image = init_image.resize((512, 512))

#         # Generate image
#         result = pipe(
#             prompt=prompt,
#             image=init_image,
#             strength=0.8,      # How much to transform the image
#             guidance_scale=7.5 # How closely to follow prompt
#         ).images[0]

#         # Save to in-memory file
#         img_io = io.BytesIO()
#         result.save(img_io, "PNG")
#         img_io.seek(0)

#         return send_file(img_io, mimetype="image/png")

#     return render_template("index.html")

# if __name__ == "__main__":
#     app.run(debug=True)








# from flask import Flask, render_template, request, jsonify
# from ml.img2img import load_model, process_images
# import os

# app = Flask(__name__)

# UPLOAD_FOLDER = "uploads"
# RESULT_FOLDER = "results"

# # Load the cartoonify "model"
# load_model()

# @app.route("/")
# def index():
#     return render_template("index.html")

# @app.route("/cartoonify", methods=["POST"])
# def cartoonify():
#     if "images" not in request.files:
#         return jsonify({"error": "No images uploaded"}), 400

#     files = request.files.getlist("images")

#     results = process_images(UPLOAD_FOLDER, RESULT_FOLDER, files)

#     return jsonify({
#         "message": "Cartoonify complete",
#         "results": [
#             {
#                 "filename": filename,
#                 "original_background": orig_path,
#                 "warm_background": warm_path
#             }
#             for filename, orig_path, warm_path in results
#         ]
#     })

# if __name__ == "__main__":
#     os.makedirs(UPLOAD_FOLDER, exist_ok=True)
#     os.makedirs(RESULT_FOLDER, exist_ok=True)
#     app.run(debug=True)













# from flask import Flask, render_template, request
# from ml.img2img import load_model
# import cv2
# import numpy as np
# import random
# import base64
# from PIL import Image
# import io

# app = Flask(__name__)
# load_model()

# warm_colors = [
#     [255, 220, 150],
#     [255, 204, 153],
#     [255, 230, 200],
#     [250, 220, 180]
# ]

# def cartoonify_image(file):
#     img = cv2.cvtColor(np.array(Image.open(file).convert("RGB")), cv2.COLOR_RGB2BGR)

#     # Smoothing
#     smooth = cv2.bilateralFilter(img, d=15, sigmaColor=150, sigmaSpace=150)

#     # Edge detection
#     gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
#     edges = cv2.Canny(gray, 150, 200)
#     edges = cv2.dilate(edges, None, iterations=0)

#     # Color boost
#     hsv = cv2.cvtColor(smooth, cv2.COLOR_BGR2HSV).astype(np.float32)
#     hsv[..., 1] *= 1.4
#     hsv[..., 2] *= 1.15
#     hsv = np.clip(hsv, 0, 255).astype(np.uint8)
#     boosted_colors = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

#     # Original background
#     cartoon_orig_bg = boosted_colors.copy()
#     cartoon_orig_bg[edges != 0] = [0, 0, 0]

#     # Warm background
#     chosen_color = random.choice(warm_colors)
#     warm_bg = np.full(img.shape, chosen_color, dtype=np.uint8)
#     hsv_img = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
#     lower_gray = np.array([0, 0, 150])
#     upper_gray = np.array([180, 50, 255])
#     background_mask = cv2.inRange(hsv_img, lower_gray, upper_gray)
#     person_mask = cv2.bitwise_not(background_mask)
#     foreground = cv2.bitwise_and(boosted_colors, boosted_colors, mask=person_mask)
#     background = cv2.bitwise_and(warm_bg, warm_bg, mask=background_mask)
#     cartoon_warm_bg = cv2.add(foreground, background)
#     cartoon_warm_bg[edges != 0] = [0, 0, 0]

#     # Convert to Base64
#     def to_base64(image):
#         pil_img = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
#         buf = io.BytesIO()
#         pil_img.save(buf, format="PNG")
#         return base64.b64encode(buf.getvalue()).decode("utf-8")

#     return to_base64(cartoon_orig_bg), to_base64(cartoon_warm_bg)


# @app.route("/", methods=["GET", "POST"])
# def index():
#     if request.method == "POST":
#         files = request.files.getlist("images")
#         results = []

#         for file in files:
#             orig_b64, warm_b64 = cartoonify_image(file)
#             results.append((orig_b64, warm_b64))

#         return render_template("index.html", results=results)

#     return render_template("index.html", results=None)


# if __name__ == "__main__":
#     app.run(debug=True)









# from flask import Flask, render_template, request
# import cv2
# import numpy as np
# import random
# import base64
# from PIL import Image
# import io

# app = Flask(__name__)

# # Warm colors for background
# warm_colors = [
#     [255, 220, 150],
#     [255, 204, 153],
#     [255, 230, 200],
#     [250, 220, 180]
# ]

# def cartoonify(img):
#     # 1. Strong smoothing
#     smooth = cv2.bilateralFilter(img, d=15, sigmaColor=150, sigmaSpace=150)

#     # 2. Edge detection
#     gray = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY)
#     edges = cv2.Canny(gray, 150, 200)
#     edges = cv2.dilate(edges, None, iterations=0)

#     # 3. Boost colors
#     hsv = cv2.cvtColor(smooth, cv2.COLOR_RGB2HSV).astype(np.float32)
#     hsv[..., 1] *= 1.4
#     hsv[..., 2] *= 1.15
#     hsv = np.clip(hsv, 0, 255).astype(np.uint8)
#     boosted_colors = cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)

#     # --- Original background ---
#     orig_bg = boosted_colors.copy()
#     orig_bg[edges != 0] = [0, 0, 0]

#     # --- Warm background ---
#     chosen_color = random.choice(warm_colors)
#     warm_bg = np.full(img.shape, chosen_color, dtype=np.uint8)

#     hsv_img = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)
#     lower_gray = np.array([0, 0, 150])
#     upper_gray = np.array([180, 50, 255])
#     background_mask = cv2.inRange(hsv_img, lower_gray, upper_gray)
#     person_mask = cv2.bitwise_not(background_mask)

#     foreground = cv2.bitwise_and(boosted_colors, boosted_colors, mask=person_mask)
#     background = cv2.bitwise_and(warm_bg, warm_bg, mask=background_mask)
#     warm_bg_img = cv2.add(foreground, background)
#     warm_bg_img[edges != 0] = [0, 0, 0]

#     return to_base64(orig_bg), to_base64(warm_bg_img)

# def to_base64(img):
#     pil_img = Image.fromarray(img)
#     buf = io.BytesIO()
#     pil_img.save(buf, format="PNG")
#     return base64.b64encode(buf.getvalue()).decode("utf-8")

# @app.route("/", methods=["GET", "POST"])
# def index():
#     results = []
#     if request.method == "POST":
#         files = request.files.getlist("images")
#         for file in files:
#             img = Image.open(file).convert("RGB")
#             img_np = np.array(img)
#             orig_b64, warm_b64 = cartoonify(img_np)
#             results.append((orig_b64, warm_b64))
#     return render_template("index.html", results=results)

# if __name__ == "__main__":
#     app.run(debug=True)












# from flask import Flask, render_template, request
# from PIL import Image
# import numpy as np
# from ml.cartoonify import cartoonify  # Import from separate module

# app = Flask(__name__)

# @app.route("/", methods=["GET", "POST"])
# def index():
#     results = []
#     if request.method == "POST":
#         files = request.files.getlist("images")
#         for file in files:
#             img = Image.open(file).convert("RGB")
#             img_np = np.array(img)
#             orig_b64, warm_b64 = cartoonify(img_np)
#             results.append((orig_b64, warm_b64))
#     return render_template("index.html", results=results)

# if __name__ == "__main__":
#     app.run(debug=True)






# from flask import Flask, render_template, request, jsonify
# from PIL import Image
# import numpy as np
# from ml.cartoonify import cartoonify  # Import from separate module

# app = Flask(__name__)

# # Serve HTML UI
# @app.route("/")
# def index():
#     return render_template("index.html")

# # Handle cartoonify API request
# @app.route("/generate-img2img", methods=["POST"])
# def generate_img2img():
#     if "image" not in request.files:
#         return jsonify({"error": "No image uploaded"}), 400

#     file = request.files["image"]
#     img = Image.open(file).convert("RGB")
#     img_np = np.array(img)

#     orig_b64, warm_b64 = cartoonify(img_np)

#     return jsonify({
#         "original_bg": orig_b64,
#         "warm_bg": warm_b64
#     })

# if __name__ == "__main__":
#     app.run(debug=True)




from flask import Flask, render_template, request, jsonify,send_file
from ml.text2img import load_model, generate_image
from PIL import Image
import numpy as np
import base64
import io

# Import your cartoonify function
from ml.cartoonify import cartoonify  



app = Flask(__name__)

print("Loading Text-to-Image model...")
pipe = load_model()  # make sure this function returns the pipeline object


# ---------- ROUTES ----------
@app.route("/")
@app.route("/fun_section")
def home():
    return render_template("fun_section.html")




@app.route("/text2img")
def text2img_page():
    return render_template("text2img.html")

@app.route("/img2img")
def img2img_page():
    return render_template("img2img.html")


# ---------- API: TEXT TO IMAGE ----------

@app.route('/generate', methods=['POST'])
def generate():
    data = request.get_json()
    prompt = data.get("prompt", "")
    quality = data.get("quality", "SD")
    style = data.get("style", "Realistic")

    image = generate_image(pipe, prompt, quality, style)

    # Save image to memory
    img_io = io.BytesIO()
    image.save(img_io, 'PNG')
    img_io.seek(0)

    # Encode the image to base64 to send back to frontend
    import base64
    img_base64 = base64.b64encode(img_io.read()).decode('utf-8')

    return jsonify({"image": img_base64})


@app.route("/generate-img2img", methods=["POST"])
def generate_img2img():
    files = request.files.getlist("images")
    results = []
    for file in files:
        img = Image.open(file).convert("RGB")
        img_np = np.array(img)
        orig_b64, warm_b64 = cartoonify(img_np)
        results.append({"original_bg": orig_b64, "warm_bg": warm_b64})
    return jsonify(results=results)



if __name__ == "__main__":
    app.run(debug=False)
