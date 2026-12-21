"""Open-vocabulary sketch recognition with CLIP (zero-shot, no training needed)."""
import numpy as np

from doodlevibe.config import MODEL_ID
from doodlevibe.config import PROMPT_TEMPLATES as TEMPLATES


class Recognizer:
    def __init__(self, model_id=MODEL_ID):
        import torch
        from transformers import CLIPModel, CLIPProcessor
        self.torch = torch
        self.model = CLIPModel.from_pretrained(model_id).eval()
        self.proc = CLIPProcessor.from_pretrained(model_id)
        self.scale = float(self.model.logit_scale.exp())
        self._text = {}

    def embed_images(self, images):
        inputs = self.proc(images=list(images), return_tensors="pt")
        with self.torch.no_grad():
            f = self.model.get_image_features(**inputs)
        f = f / f.norm(dim=-1, keepdim=True)
        return f.cpu().numpy()

    def _embed_labels(self, labels):
        prompts = [t.format(l) for l in labels for t in TEMPLATES]
        tok = self.proc(text=prompts, return_tensors="pt", padding=True)
        with self.torch.no_grad():
            f = self.model.get_text_features(**tok)
        f = f / f.norm(dim=-1, keepdim=True)
        f = f.reshape(len(labels), len(TEMPLATES), -1).mean(dim=1)
        f = f / f.norm(dim=-1, keepdim=True)
        return f.cpu().numpy()

    def text_matrix(self, labels):
        missing = [l for l in labels if l not in self._text]
        if missing:
            for l, v in zip(missing, self._embed_labels(missing)):
                self._text[l] = v
        return np.stack([self._text[l] for l in labels])

    def classify(self, image_emb, labels, k=5):
        logits = self.scale * self.text_matrix(labels) @ image_emb
        logits -= logits.max()
        probs = np.exp(logits) / np.exp(logits).sum()
        idx = np.argsort(-probs)[:k]
        return [(labels[i], float(probs[i])) for i in idx]
