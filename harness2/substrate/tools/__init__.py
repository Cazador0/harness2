# Copyright 2026 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     https://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tools and runtime execution primitives for agent substrates.

Pipeline: re-exports file_editor. No production module imports this package today;
tests/test_file_editor covers it.
"""

from .file_editor import (
    AmbiguousTargetError,
    FileEditor,
    ReplacementError,
    SyntaxValidationError,
    replace_file_content,
)

__all__ = [
    "AmbiguousTargetError",
    "FileEditor",
    "ReplacementError",
    "SyntaxValidationError",
    "replace_file_content",
]
