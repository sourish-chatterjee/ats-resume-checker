class AppError(Exception):
    status_code = 400
    error_code = "unknown"
    def __init__(self, message):
        self.message = message

class PasswordProtectedError(AppError):
    status_code = 400
    error_code = "password_protected"
    def __init__(self):
        super().__init__("This file is password-protected. Please upload an unlocked version.")

class CorruptedFileError(AppError):
    status_code = 400
    error_code = "corrupted"
    def __init__(self):
        super().__init__("This file appears to be corrupted or unreadable. Please check the file and try again.")

class OversizedFileError(AppError):
    status_code = 413
    error_code = "oversized"
    def __init__(self, max_mb):
        super().__init__(f"File is too large. Maximum size is {max_mb}MB.")

class UnsupportedFormatError(AppError):
    status_code = 415
    error_code = "unsupported_format"
    def __init__(self):
        super().__init__("Only PDF files are supported. Please upload a .pdf file.")

class TextExtractionFailure(Exception):
    pass