import importlib

import pytest


@pytest.mark.parametrize(
    "module",
    ["bot", "handlers.admin", "handlers.user", "handlers.start", "handlers.common",
     "keyboards.admin_keyboard", "keyboards.inline_keyboard", "keyboards.user_keyboard",
     "services.zip_service", "services.query_service", "filters.admin_filter"],
)
def test_module_imports_with_current_aiogram(module):
    """Catches API breakage when aiogram or other dependencies are upgraded."""
    importlib.import_module(module)
