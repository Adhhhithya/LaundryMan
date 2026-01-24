import sys
import os
import torch
from torchvision import transforms
from PIL import Image
import ast

# Setup paths
CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
TEXTILENET_DIR = os.path.join(CURRENT_DIR, "textilenet")
SRC_DIR = os.path.join(TEXTILENET_DIR, "src")
LABELS_PATH = os.path.join(TEXTILENET_DIR, "labels", "fabric_label.txt")
WEIGHTS_PATH = os.path.join(TEXTILENET_DIR, "baselines", "TextileNet-fabric", "resnet18_ckpt.pth")

# Add src to sys.path to import local modules from TextileNet
sys.path.append(SRC_DIR)

try:
    from resnet_model import get_resnet18
except ImportError:
    # Only fail if we are actually running inference, 
    # but for now we might be just setting up.
    # However since we are in the detector implementation, we expect it to work.
    pass

class FabricDetector:
    def __init__(self):
        self.device = torch.device("cpu") # User requested CPU by default
        self.classes = self._load_classes()
        self.model = self._load_model()
        self.transform = transforms.Compose([
            transforms.Resize((224, 224)),
            transforms.ToTensor(),
        ])
        
    def _load_classes(self):
        with open(LABELS_PATH, 'r') as f:
            content = f.read()
            # The file content is a python dict string: {'canvas': 0, ...}
            # key is label, value is index
            label_map = ast.literal_eval(content)
            
        # Invert to get index -> label
        idx_to_label = {v: k for k, v in label_map.items()}
        return idx_to_label

    def _load_model(self):
        # Determine num_classes
        num_classes = len(self.classes)
        
        # Instantiate model
        model = get_resnet18(num_classes=num_classes)
        
        # Load weights
        if os.path.exists(WEIGHTS_PATH):
            checkpoint = torch.load(WEIGHTS_PATH, map_location=self.device)
            # Checkpoint contains 'model', 'acc', 'epoch'
            if 'model' in checkpoint:
                state_dict = checkpoint['model']
                
                # Handling DataParallel wrap if present in checkpoint (keys start with module.)
                # The training script uses DataParallel if >1 GPU. 
                # We need to check if keys have "module." prefix.
                new_state_dict = {}
                for k, v in state_dict.items():
                    if k.startswith('module.'):
                        new_state_dict[k[7:]] = v
                    else:
                        new_state_dict[k] = v
                
                model.load_state_dict(new_state_dict)
            else:
                # Provide fallback or raw load if structure is different
                model.load_state_dict(checkpoint)
        else:
            print(f"Warning: Weights not found at {WEIGHTS_PATH}")
            
        model.to(self.device)
        model.eval()
        return model

    def detect(self, image_path: str) -> dict:
        try:
            image = Image.open(image_path).convert('RGB')
            tensor = self.transform(image).unsqueeze(0).to(self.device)
            
            with torch.no_grad():
                outputs = self.model(tensor)
                probabilities = torch.nn.functional.softmax(outputs, dim=1)
                confidence, predicted_idx = probabilities.max(1)
                
                confidence_val = confidence.item()
                idx = predicted_idx.item()
                label = self.classes.get(idx, "Unknown")
                
                return {
                    "fabric": label,
                    "confidence": round(confidence_val, 4)
                }
        except Exception as e:
            print(f"Error during detection: {e}")
            return {
                "fabric": "error",
                "confidence": 0.0
            }

# Singleton instance
_detector = None

def detect_fabric(image_path: str) -> dict:
    global _detector
    if _detector is None:
        _detector = FabricDetector()
    return _detector.detect(image_path)
