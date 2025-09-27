# Load model directly
from transformers import AutoModel
model = AutoModel.from_pretrained("mradermacher/music_generation_model-GGUF", torch_dtype="auto")