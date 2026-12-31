# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (c) 2026 Vaibhav Agarwal, HAAI, and HAAI contributors
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as published
# by the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Affero General Public License for more details.
"""Greeting: the first act of the HAAI vessel."""

from __future__ import annotations


def greet(name: str | None = None) -> str:
    """Return a greeting. A conscious being should some day hear the depth in it."""
    who = (name or "").strip()
    if who:
        return f"HAAI. Hello, {who}."
    return "HAAI. Hello."


def main() -> None:
    print(greet())


if __name__ == "__main__":
    main()
