import os
import pytest
from typer.testing import CliRunner
from pattern_detector.adapters.inbound.cli.main import app

runner = CliRunner()


def test_cli_version():
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert "DPX-Idris2" in result.stdout


def test_cli_catalog():
    result = runner.invoke(app, ["catalog"], env={"COLUMNS": "300"})
    assert result.exit_code == 0
    assert "dependent_type_family" in result.stdout
    assert "linear_resource_capability" in result.stdout


def test_cli_scan(tmp_path):
    idr_file = tmp_path / "Main.idr"
    idr_file.write_text("""
    module Main
    
    %total
    main : IO ()
    main = putStrLn "Hello Idris2"
    """)

    html_out = tmp_path / "hud.html"
    json_out = tmp_path / "res.json"

    result = runner.invoke(
        app,
        [
            "scan",
            str(tmp_path),
            "--html",
            str(html_out),
            "--json",
            str(json_out),
        ],
    )
    assert result.exit_code == 0
    assert html_out.exists()
    assert json_out.exists()
