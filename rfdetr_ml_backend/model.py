from label_studio_ml.model import LabelStudioMLBase
from label_studio_ml.response import ModelResponse
from rfdetr import RFDETRBase, RFDETRMedium
from PIL import Image
import supervision as sv

class RFDETRModel(LabelStudioMLBase):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.model = RFDETRMedium(pretrain_weights="models/checkpoint_best.pth")
        # self.model.optimize_for_inference()

    def predict(self, tasks, **kwargs):
        predictions = []
        for task in tasks:
            image_path = self.get_local_path(task['data']['image'], task_id=task['id'])
            image = Image.open(image_path)
            detections = self.model.predict(image, threshold=0.5)
            class_names = self.model.class_names.values()
            class_dict = {i: name for i, name in enumerate(class_names)}
            regions = []
            for box, label, score in zip(sv.xyxy_to_xywh(detections.xyxy), detections.class_id, detections.confidence):
                x, y, width, height = box
                regions.append({
                        "from_name": "label",
                        "to_name": "image",
                        "type": "rectanglelabels",
                        "value": {
                            "x": float(x) / image.width * 100,
                            "y": float(y) / image.height * 100,
                            "width": float(width) / image.width * 100,
                            "height": float(height) / image.height * 100,
                            "rectanglelabels": [class_dict.get(label)] # or use str(int(label)) if needed
                        },
                        "score": float(score)
                })
            all_scores = [region["score"] for region in regions if "score" in region]
            avg_score = sum(all_scores) / max(len(all_scores), 1)
            prediction = {
                "result": regions,
                "model_version": "v1.0",
                "score": avg_score,

            }
            predictions.append(prediction)
        print(predictions)
        return ModelResponse(predictions=predictions)