# video-studio fork: pip-install facenet-pytorch --no-deps before pulidflux imports it.
# Upstream lldacing/ComfyUI_PuLID_Flux_ll comments out facenet-pytorch in
# requirements.txt because the wheel pins torch<2.3.0 and would downgrade
# the host torch. Installing with --no-deps gives us the package without the
# torch downgrade. ComfyDeploy free plan blocks prestart_command, so this
# runs at custom-node import time on every cold start (pip is a no-op once
# the wheel is in site-packages of the warm container).
import subprocess
import sys


def _ensure_facenet_pytorch():
    try:
        import facenet_pytorch  # noqa: F401
        return
    except ImportError:
        pass
    print('[ComfyUI_PuLID_Flux_ll] facenet-pytorch missing; installing --no-deps')
    try:
        subprocess.check_call([
            sys.executable, '-m', 'pip', 'install', '--no-deps',
            '--disable-pip-version-check', '--quiet',
            'facenet-pytorch',
        ])
        print('[ComfyUI_PuLID_Flux_ll] facenet-pytorch install complete')
    except subprocess.CalledProcessError as e:
        print(f'[ComfyUI_PuLID_Flux_ll] facenet-pytorch install FAILED: {e}')
        raise


_ensure_facenet_pytorch()

from .pulidflux import NODE_CLASS_MAPPINGS, NODE_DISPLAY_NAME_MAPPINGS

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
