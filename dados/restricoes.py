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
        "dias": ["SEG", "TER", "QUI", "SEX"],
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
    },

    "Alessandra": {
        "quarta": False,
        "periodo": "PP_SP",
    },

    "Emilene": {
        "dias": ["SEG", "TER", "QUA", "QUI"],
        "periodo": "PP_SP",
    },

    "Giselica": {
        "dias": ["SEG", "TER", "QUI", "SEX"],
        "periodo": "PP",
    },

    "Helena": {
    
        ("SEG", 1),
        ("SEG", 2),
        ("SEG", 3),
        ("SEG", 4),

        ("TER", 1),
        ("TER", 2),
        ("TER", 3),
        ("TER", 4),

        ("QUI", 1),
        ("QUI", 2),
        ("QUI", 3),
        ("QUI", 4),
    },


    "Laécio": {
        "segunda": "PP",
        "terca": "SP",
        "quarta": "SP",
        "quinta": "SP",
        "sexta": "PP",
    },

    "Elvis": {
        "dias": ["SEG", "QUI", "SEX"],
        "periodo": "PP",
    },

}