from django.conf import settings
from django.core.exceptions import ValidationError

from zxcvbn import zxcvbn


class LengthPasswordValidator:
    """
    Validates that the password length is inside a range.
    """

    def __init__(self, min_length=None, max_length=None):
        self._min_length = min_length
        self._max_length = max_length

    @property
    def min_length(self):
        return (
            self._min_length
            if self._min_length is not None
            else settings.PASSWORD_MIN_LENGTH
        )

    @property
    def max_length(self):
        return (
            self._max_length
            if self._max_length is not None
            else settings.PASSWORD_MAX_LENGTH
        )

    def validate(self, password, user=None):
        min_len = self.min_length
        max_len = self.max_length

        assert (
            max_len > min_len and min_len > 0 and max_len > 0
        ), "Invalid LengthPasswordValidator"

        password_length = len(password)

        if password_length < min_len:
            raise ValidationError(
                f"This password is too short. It must contain at least {min_len} characters.",
                code="password_too_short",
            )

        elif password_length > max_len:
            raise ValidationError(
                f"This password is too long. It must contain at most {max_len} characters.",
                code="password_too_long",
            )
    def get_help_text(self):
        return f"The password must contain between {self.min_length} and {self.max_length} characters."


class StrengthPasswordValidator:
    """
    Validates a password using the zxcvbn strength estimator.
    Strength is configured via settings.PASSWORD_STRENGTH (or overridden in __init__).
    Possible values are:

    * 0 # too guessable: risky password. (guesses < 10^3)
    * 1 # very guessable: protection from throttled online attacks. (guesses < 10^6)
    * 2 # somewhat guessable: protection from unthrottled online attacks. (guesses < 10^8)
    * 3 # safely unguessable: moderate protection from offline slow-hash scenario. (guesses < 10^10)
    * 4 # very unguessable: strong protection from offline slow-hash scenario. (guesses >= 10^10)
    """

    def __init__(self, strength=None):
        self._strength = strength

    @property
    def strength(self):
        return (
            self._strength
            if self._strength is not None
            else settings.PASSWORD_STRENGTH
        )

    def validate(self, password, user=None):
        required_strength = self.strength
        assert 0 <= required_strength <= 4, "Invalid StrengthPasswordValidator strength."

        user_inputs = (
            [
                user.email,
                user.username,
            ]
            if user is not None
            else []
        )

        # note I truncate the password to the 1st 64 characters to prevent DoS
        # (if they pass zxcvbn, we can assume it's already crazy-strong)
        password_results = zxcvbn(password[:64], user_inputs=user_inputs)

        if password_results["score"] < required_strength:
            error_msg = "The password must not be weak."
            # error_msg += password_results["feedback"]["warning"]
            # error_msg += "; ".join(password_results["feedback"]["suggestions"])
            raise ValidationError(error_msg, code="password_too_weak")

    def get_help_text(self):
        return "The password must be strong."

