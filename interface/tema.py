"""
Configuração visual do Mentiva Horários.
"""

import customtkinter as ctk


COR_PRIMARIA = "#1976D2"
COR_SECUNDARIA = "#1565C0"
COR_MENU = "#0F172A"
COR_FUNDO = "#F4F6F8"
COR_TEXTO = "#FFFFFF"


def configurar_tema() -> None:
    """
    Configura o tema global da aplicação.
    """

    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("blue")
    