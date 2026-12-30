"""Typed private-alpha goals and their existing nutrition target modes."""

BUILD_MUSCLE = 'build_muscle'
BUILD_MUSCLE_ONLY = 'Only Build muscle is available for programme generation.'
NUTRITION_GOALS = {
    'lose_fat': 'lose_weight',
    'maintain_weight': 'maintain_weight',
    'gain_muscle_mass': 'gain_muscle',
    'body_recomposition': 'maintain_weight',
}


def validate_intent(objective, composition):
    if objective != BUILD_MUSCLE:
        raise ValueError(BUILD_MUSCLE_ONLY)
    if not isinstance(composition,str) or composition not in NUTRITION_GOALS:
        raise ValueError('Choose a supported body-composition goal.')


def require_generation_goal(profile):
    if (profile.get('training_objective', BUILD_MUSCLE) != BUILD_MUSCLE
            or (profile['primary_goal'], profile['sport']) != ('hypertrophy', 'resistance')):
        raise ValueError(BUILD_MUSCLE_ONLY)


def composition_from_legacy(goal, current=None):
    if current in NUTRITION_GOALS and NUTRITION_GOALS[current] == goal:
        return current
    return {'lose_weight':'lose_fat', 'gain_muscle':'gain_muscle_mass'}.get(goal,'maintain_weight')
