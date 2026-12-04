"""Compatibility entry for the single maintained N1-4 figure generator."""
from pathlib import Path
import runpy
runpy.run_path(str(Path(__file__).with_name('绘制精简图.py')),run_name='__main__')
