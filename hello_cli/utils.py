import logging
import platform
import sys
from typing import Dict

def configure_logging(verbose: bool = False) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    log_format = "%(asctime)s [%(levelname)s] %(message)s" if verbose else "%(message)s"
    logging.basicConfig(level=level, format=log_format, stream=sys.stdout)

def get_system_diagnostics() -> Dict[str, str]:
    return {
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "processor": platform.processor() or "Unknown",
        "system": platform.system(),
    }
