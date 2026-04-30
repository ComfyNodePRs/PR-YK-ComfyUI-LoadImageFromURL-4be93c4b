import requests
import numpy as np
import torch
from PIL import Image
from io import BytesIO


class YKLoadImageFromURL:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "url": ("STRING", {"default": "", "placeholder": "输入图片URL"}),
            }
        }

    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("image",)
    FUNCTION = "load_image"
    CATEGORY = "YK-ComfyUI"

    def load_image(self, url):
        if not isinstance(url, str) or not url.strip():
            raise ValueError("请输入有效的图片URL")

        u = url.strip()
        try:
            resp = requests.get(u, timeout=30)
            resp.raise_for_status()
            img = Image.open(BytesIO(resp.content)).convert("RGB")
            img_array = np.array(img).astype(np.float32) / 255.0
            tensor = torch.from_numpy(img_array)[None,]  # [1, H, W, 3]
            return (tensor,)
        except Exception as e:
            raise RuntimeError(f"下载图片失败 ({u}): {e}")


NODE_CLASS_MAPPINGS = {
    "YK_LoadImageFromURL": YKLoadImageFromURL
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "YK_LoadImageFromURL": "YK-LoadImageFromURL"
}
