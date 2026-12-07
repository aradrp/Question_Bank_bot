import pytest

from services.file_service import FileService

MB = 1024 * 1024


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("  Linear Algebra  ", "Linear Algebra"),
        ("../../etc/passwd", "etc_passwd"),
        ("", "unnamed"),
    ],
)
def test_sanitize_name(raw, expected):
    result = FileService.sanitize_name(raw)
    assert "/" not in result and ".." not in result
    assert result == expected


def test_unique_filename_keeps_pdf_extension_and_is_unique():
    a = FileService.unique_filename("exam 1.pdf")
    b = FileService.unique_filename("exam 1.pdf")
    assert a.endswith(".pdf") and b.endswith(".pdf")
    assert a != b


def test_validate_pdf_accepts_valid_file():
    assert FileService.validate_pdf(b"%PDF-1.7 ...", "exam.pdf", 50 * MB) is None


@pytest.mark.parametrize(
    "data, name",
    [
        (b"%PDF-1.7", "exam.docx"),        # wrong extension
        (b"hello", "exam.pdf"),            # missing PDF header
        (b"%PDF" + b"0" * (2 * MB), "big.pdf"),  # too large for 1 MB limit
    ],
)
def test_validate_pdf_rejects_bad_files(data, name):
    assert FileService.validate_pdf(data, name, 1 * MB) is not None
