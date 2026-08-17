
from __future__ import annotations

import sys
from pathlib import Path
from typing import TYPE_CHECKING

from pylint import reporters
from pylint.config.config_file_parser import _ConfigurationFileParser
from pylint.config.exceptions import _UnrecognizedOptionError
from pylint.utils import utils

if TYPE_CHECKING:
    from pylint.lint import PyLinter


def _config_initialization(
    linter: PyLinter,
    args_list: list[str],
    reporter: reporters.BaseReporter | reporters.MultiReporter | None = None,
    config_file: None | str | Path = None,
    verbose_mode: bool = False,
) -> list[str]:
    config_file = Path(config_file) if config_file else None

    linter.set_current_module(str(config_file) if config_file else None)

    config_file_parser = _ConfigurationFileParser(verbose_mode, linter)
    try:
        config_data, config_args = config_file_parser.parse_config_file(
            file_path=config_file
        )
    except OSError as ex:
        print(ex, file=sys.stderr)
        sys.exit(32)

    if "init-hook" in config_data:
        exec(utils._unquote(config_data["init-hook"]))  # pylint: disable=exec-used

    if "load-plugins" in config_data:
        linter.load_plugin_modules(utils._splitstrip(config_data["load-plugins"]))

    try:
        linter._parse_configuration_file(config_args)
    except _UnrecognizedOptionError as exc:
        msg = ", ".join(exc.options)
        linter.add_message("unrecognized-option", line=0, args=msg)

    if reporter:
        linter.set_reporter(reporter)

    linter.set_current_module("Command line")

    parsed_args_list = linter._parse_command_line_configuration(args_list)

    unrecognized_options: list[str] = []
    for opt in parsed_args_list:
        if opt.startswith("--"):
            unrecognized_options.append(opt[2:])
        elif opt.startswith("-"):
            unrecognized_options.append(opt[1:])
    if unrecognized_options:
        msg = ", ".join(unrecognized_options)
        linter._arg_parser.error(f"Unrecognized option found: {msg}")

    linter.set_current_module("Command line or configuration file")

    linter.load_plugin_configuration()

    if not parsed_args_list:
        print(linter.help())
        sys.exit(32)

    linter.enable_fail_on_messages()

    linter._parse_error_mode()

    return parsed_args_list
