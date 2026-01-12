"""Exception hierarchy for the PulseGrid SDK."""


class PulseGridError(Exception):
    """Base class for every error raised by the SDK."""


class UploadRejected(PulseGridError):
    """Raised when the ingestion API rejects a reading payload."""


class AuthenticationError(PulseGridError):
    """Raised when the API key is missing, expired or revoked."""
