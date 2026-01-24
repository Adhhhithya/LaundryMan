from pathlib import Path
import torch
from PIL import Image
from torchvision import transforms
import ast


_device = "cuda" if torch.cuda.is_available() else "cpu"
_model = None
_idx_to_label = None


def _get_textilenet_root() -> Path:
    # backend/app/services -> backend
    backend_dir = Path(__file__).resolve().parents[2]
    return backend_dir / "fabric_detection" / "textilenet"


def _load_labels() -> dict:
    global _idx_to_label
    if _idx_to_label is not None:
        return _idx_to_label
    labels_path = _get_textilenet_root() / "labels" / "fabric_label.txt"
    mapping_text = labels_path.read_text(encoding="utf-8").strip()
    label_to_idx = ast.literal_eval(mapping_text)
    idx_to_label = {v: k for k, v in label_to_idx.items()}
    _idx_to_label = idx_to_label
    return _idx_to_label


def _get_model() -> torch.nn.Module:
    global _model
    if _model is not None:
        return _model

    textilenet_src = _get_textilenet_root() / "src"
    # Allow importing resnet_model from TextileNet
    import sys
    sys.path.insert(0, str(textilenet_src))
    from resnet_model.resnet import get_resnet18  # type: ignore

    num_classes = len(_load_labels())
    model = get_resnet18(num_classes=num_classes)

    # Load baseline weights (fabric + resnet18)
    weights_path = _get_textilenet_root() / "baselines" / "TextileNet-fabric" / "resnet18_ckpt.pth"
    ckpt = torch.load(str(weights_path), map_location=_device)
    # Handle different checkpoint formats
    state_dict = ckpt
    if isinstance(ckpt, dict) and "model" in ckpt:
        state_dict = ckpt["model"]
    # Remove 'module.' prefix if present (from DataParallel)
    new_state = {}
    for k, v in state_dict.items():
        nk = k.replace("module.", "")
        new_state[nk] = v
    model.load_state_dict(new_state, strict=False)
    model.eval()
    model.to(_device)
    _model = model
    return _model


_transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
])


def detect_fabric(image_path: str) -> dict:
    model = _get_model()
    labels = _load_labels()
    image = Image.open(image_path).convert("RGB")
    img = _transform(image).unsqueeze(0).to(_device)
    with torch.no_grad():
        outputs = model(img)
        probs = torch.softmax(outputs, dim=1)
        conf, idx = torch.max(probs, dim=1)
    return {
        "fabric": labels[idx.item()],
        "confidence": round(conf.item(), 4),
    }
