"""Regression tests for preserving evidence artwork inside animated picture windows."""

from __future__ import annotations

import pytest
import numpy as np
from PIL import Image, ImageDraw

from factory.media.illustrated_styles import _fit_pan


@pytest.mark.parametrize("progress", [0.0, 0.5, 1.0])
def test_fit_pan_keeps_all_four_source_corners_visible(progress: float) -> None:
    source = Image.new("RGB", (912, 600), "#F4F1EA")
    draw = ImageDraw.Draw(source)
    markers = {
        "#F00000": (0, 0, 119, 119),
        "#00D000": (source.width - 120, 0, source.width - 1, 119),
        "#0000F0": (0, source.height - 120, 119, source.height - 1),
        "#E0C000": (source.width - 120, source.height - 120,
                    source.width - 1, source.height - 1),
    }
    for color, box in markers.items():
        draw.rectangle(box, fill=color)

    picture = _fit_pan(source, (614, 421), progress)

    assert picture.size == (614, 421)
    pixels = np.asarray(picture.convert("RGB")).reshape(-1, 3)
    for color in markers:
        expected = np.array([int(color[index:index + 2], 16) for index in (1, 3, 5)])
        assert int(np.all(pixels == expected, axis=1).sum()) > 100


def test_fit_pan_placeholder_keeps_requested_dimensions() -> None:
    assert _fit_pan(None, (614, 421), 0.5).size == (614, 421)
