class DomainError(Exception):
    """Game rule violated. The message is written for the player."""


class BelowSpent(DomainError):
    """Attempt to lower a value below what was already spent."""


class InvalidSpend(DomainError):
    """Item that the attributes, points or capacity do not allow."""


class InvalidChoice(DomainError):
    """Archetype or weapon class that does not exist, or more weapon classes than allowed."""


class CharacterNotFound(DomainError):
    pass
