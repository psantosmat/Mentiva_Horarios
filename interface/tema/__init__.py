"""
Recursos visuais compartilhados da interface.
"""

from .cores import *
from .espacamentos import *
from .fontes import *
"""
Recursos visuais compartilhados da interface.
"""

import customtkinter as ctk

from .cores import *
from .espacamentos import *
from .fontes import *


def configurar_tema() -> None:
    """
    Configura o tema visual padrão do Mentiva.
    """

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
