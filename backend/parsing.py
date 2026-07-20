import pdfplumber
from errors import PasswordProtectedError, CorruptedFileError

class ParsedDocument:
    def __init__(self, file_stream):
        try:
            self.pdf = pdfplumber.open(file_stream)
        except pdfplumber.PDFSyntaxError as e:
            if "password" in str(e).lower():
                raise PasswordProtectedError()
            raise CorruptedFileError() from e
        except Exception:
            raise CorruptedFileError()

        self.pages = self.pdf.pages
        self._chars = None
        self._words = None
        self._images = None
        self._tables = None

    def close(self):
        self.pdf.close()

    @property
    def chars(self):
        if self._chars is None:
            self._chars = [c for page in self.pages for c in page.chars]
        return self._chars

    @property
    def words(self):
        if self._words is None:
            self._words = [w for page in self.pages for w in page.extract_words()]
        return self._words

    @property
    def images(self):
        if self._images is None:
            self._images = []
            for page in self.pages:
                self._images.extend(page.images)
        return self._images

    @property
    def tables(self):
        if self._tables is None:
            self._tables = []
            for page in self.pages:
                self._tables.extend(page.find_tables())
        return self._tables

    def has_extractable_text(self):
        return len(self.chars) > 0