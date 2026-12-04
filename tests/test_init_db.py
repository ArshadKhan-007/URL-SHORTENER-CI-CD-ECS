"""Tests for the database bootstrap command used by the container."""

import runpy

from sqlalchemy import create_engine, inspect

from app import database


def test_init_db_command_creates_urls_table_and_can_run_again(monkeypatch):
    engine = create_engine("sqlite://")
    monkeypatch.setattr(database, "engine", engine)
    try:
        assert not inspect(engine).has_table("urls")

        runpy.run_module("app.init_db", run_name="__main__")
        assert inspect(engine).has_table("urls")

        runpy.run_module("app.init_db", run_name="__main__")
        assert inspect(engine).has_table("urls")
    finally:
        engine.dispose()
