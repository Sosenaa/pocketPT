"""Frozen Stage8.4 dependency; opt-in isolated alpha, no provider or solver."""
MAJOR_PUSH={'horizontal_push','vertical_push'}
MAJOR_PULL={'horizontal_pull','vertical_pull'}
KNEE={'squat','knee_extension'}
POSTERIOR={'hinge','knee_flexion','hip_extension'}
MAJOR_LOWER={'squat','hinge','hip_extension'}

def purpose_requirements(purpose,focus):
    if purpose=='full':return [MAJOR_LOWER,MAJOR_PUSH,MAJOR_PULL]
    if purpose=='upper':return [MAJOR_PUSH,MAJOR_PULL]
    if purpose=='lower':return [KNEE,POSTERIOR]
    if purpose=='push':return [MAJOR_PUSH]
    if purpose=='pull':return [MAJOR_PULL]
    if purpose=='restricted':return [MAJOR_LOWER,MAJOR_PUSH|MAJOR_PULL]
    return []
