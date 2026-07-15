"""
Restrições oficiais dos professores.
"""

RESTRICOES = {

    "Wagner": {
        "pp_min": 15,
        "pp_max": 15,
        "maximo_dia": 6,
    },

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

    "Helena": {
        "dias": ["SEG", "TER", "QUI"],
        "periodo": "PP",
    },

    "Emilene": {
        "dias": ["SEG", "TER", "QUA", "QUI"],
        "periodo": "SP",
    },

    "Alessandra": {
        "quarta": False,
        "periodo": "PP",
    },

    "Dulcina": {
        "segunda": "PP_SP",
        "quarta": "PP",
        "quinta": "PP",
    },

}