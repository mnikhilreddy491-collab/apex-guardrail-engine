# Custom exception hierarchy for Aegis Guardrail Engine

class AegisError(Exception):
    """Base exception class for all Aegis errors."""
    pass

class PolicyError(AegisError):
    """Raised when policy schema, structure, or validation constraints are violated."""
    pass

class CycleError(PolicyError):
    """Raised when a circular inheritance dependency is detected."""
    pass

class SecretCycleError(PolicyError):
    """Raised when circular interpolation references are detected in secrets."""
    pass

class DepthError(PolicyError):
    """Raised when secret interpolation depth limit is exceeded."""
    pass

class ResolutionError(PolicyError):
    """Raised when a template variable or policy node is unresolved or missing."""
    pass

class InconsistentMROError(CycleError):
    """Raised when C3 Method Resolution Order fails due to conflicting inheritance hierarchy."""
    pass
