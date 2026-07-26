"""
Restrições oficiais dos professores.
"""

RESTRICOES = {
    # ==========================================================
    # PROFESSORES-BASE
    # ==========================================================
    "Auxiliadora": {
        "dias": ["SEG", "QUA", "QUI", "SEX"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Mara": {
        "dias": ["SEG", "TER", "QUA", "SEX"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Cristiana": {
        "dias": ["SEG", "QUA", "QUI", "SEX"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Wagner": {
        # Wagner não possui folga.
        "pp_min": 12,
        "pp_max": 20,
        "maximo_dia": 7,
    },
    "Mareny": {
        "dias": ["SEG", "TER", "QUA", "QUI"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Arielly": {
        "dias": ["SEG", "TER", "QUA", "QUI"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Jair": {
        "dias": ["TER", "QUA", "QUI", "SEX"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Célia": {
        "dias": ["SEG", "TER", "QUI", "SEX"],
        "pp_min": 12,
        "pp_max": 16,
    },
    "Mari": {
        "segunda": "TODAS",
        "terca": "TODAS",
        "quarta": "PP",
        "quinta": "PP",
        "sexta": "PP",
        "pp_min": 12,
        "pp_max": 16,
    },
    "Crispim": {
        "dias": ["TER", "QUA", "QUI", "SEX"],
        "pp_min": 12,
        "pp_max": 16,
    },
    # ==========================================================
    # PROFESSORES NÃO-BASE
    # ==========================================================
    "Ademildo": {
        "dias": ["SEG", "TER", "QUA"],
        "periodo": "SP",
    },
    "Reginaldo": {
        "dias": ["TER", "QUI", "SEX"],
        "periodo": "PP",
    },
    "Luana": {
        "periodo": "SP",
    },
    "Judokan": {
        "segunda": "SP",
        "terca": "PP_SP",
        "quarta": "PP_SP",
        "quinta": "PP",
    },
    "Ivan": {
        "segunda": "PP_SP",
        "quarta": "PP",
    },
    "Ana Paula": {
        "terca": "PP",
        "quarta": "PP_SP",
        "sexta": "SP",
    },
    "Mariana": {
        "dias": ["QUA", "SEX"],
    },
    "Dulcina": {
        "segunda": "PP",
        "quarta": "PP",
        "quinta": "PP",
        "sexta": "PP",
    },
    "Alessandra": {
        "quarta": False,
        "periodo": "PP_SP",
    },
    "Emilene": {
        "dias": ["SEG", "TER", "QUA", "QUI"],
        "periodo": "PP_SP",
    },
    "Gisélica": {
        "dias": ["SEG", "TER", "QUI", "SEX"],
        "periodo": "PP",
    },
    "Helena": {
        "dias": ["SEG", "TER", "QUA", "QUI"],
        "periodo": "PP",
    },
    "Laécio": {
        "segunda": "PP",
        "terca": "SP",
        "quarta": "SP",
        "quinta": "SP",
        "sexta": "PP",
    },
    "Elvis": {
        "dias": ["SEG", "TER", "QUA", "QUI", "SEX"],
        "periodo": "PP",
        "periodo": "SP",
    },
}
