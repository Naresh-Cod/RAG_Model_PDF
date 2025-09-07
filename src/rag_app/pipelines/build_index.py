from pathlib import Path
from ..utils.index_builder import build_index

def build_index_cli(input_folder: str, out_folder: str, chunk_size: int, chunk_overlap: int):
    path = build_index(input_folder, out_folder, chunk_size, chunk_overlap)
    print(f"Index built at: {path}")
