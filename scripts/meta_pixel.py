"""Shared Meta Pixel snippet for generator templates and new pages."""
from pathlib import Path

META_PIXEL_ID = "741103192736588"
META_PIXEL_HEAD = (Path(__file__).with_name("meta_pixel.html").read_text())
