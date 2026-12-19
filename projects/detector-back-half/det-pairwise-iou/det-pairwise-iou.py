
import torch

def pairwise_iou(boxes_a: torch.Tensor, boxes_b: torch.Tensor, box_format: str) -> torch.Tensor:

    # Convert to float64 without modifying original tensors
    a = boxes_a.to(torch.float64)
    b = boxes_b.to(torch.float64)

    # Convert both inputs to xyxy format
    if box_format == "xywh":
        a = torch.cat([a[:, :2], a[:, :2] + a[:, 2:]], dim=1)
        b = torch.cat([b[:, :2], b[:, :2] + b[:, 2:]], dim=1)

    elif box_format == "cxcywh":
        a = torch.cat([a[:, :2] - a[:, 2:] / 2,
                       a[:, :2] + a[:, 2:] / 2], dim=1)

        b = torch.cat([b[:, :2] - b[:, 2:] / 2,
                       b[:, :2] + b[:, 2:] / 2], dim=1)

    elif box_format != "xyxy":
        raise ValueError("Invalid box format")

    # Extract coordinates
    ax1, ay1, ax2, ay2 = a.unbind(dim=1)
    bx1, by1, bx2, by2 = b.unbind(dim=1)

    # Find intersection corners using broadcasting
    x1 = torch.maximum(ax1[:, None], bx1[None, :])
    y1 = torch.maximum(ay1[:, None], by1[None, :])

    x2 = torch.minimum(ax2[:, None], bx2[None, :])
    y2 = torch.minimum(ay2[:, None], by2[None, :])

    # Calculate intersection area
    inter_w = (x2 - x1).clamp(min=0)
    inter_h = (y2 - y1).clamp(min=0)

    intersection = inter_w * inter_h

    # Calculate individual areas
    area_a = (ax2 - ax1) * (ay2 - ay1)
    area_b = (bx2 - bx1) * (by2 - by1)

    # Calculate union
    union = area_a[:, None] + area_b[None, :] - intersection

    # Avoid division by zero
    iou = torch.where(
        union > 0,
        intersection / union.clamp(min=1e-12),
        torch.zeros_like(union)
    )

    return iou
