"""Rend chaque scène en MP4 720p dans ressources/animations/<cle>.mp4"""
import sys, os, shutil
sys.path.insert(0, os.path.dirname(__file__))
from manim import config, tempconfig
import scenes
racine = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "ressources", "animations"))
cles = sys.argv[1:] or list(scenes.SCENES)
for cle in cles:
  try:
    with tempconfig({"pixel_height": 720, "pixel_width": 1280, "frame_rate": 24, "media_dir": "/tmp/manim", "output_file": cle, "disable_caching": True, "verbosity": "ERROR", "progress_bar": "none"}):
        s = scenes.SCENES[cle](); s.render()
        shutil.copy(str(s.renderer.file_writer.movie_file_path), os.path.join(racine, cle + ".mp4"))
        print("OK", cle, flush=True)
  except Exception as e:
    print("ECHEC", cle, e, flush=True)
