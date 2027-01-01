"""Main endpoint for the fools project."""

import typer

import fools.calcs.commands as calc_commands
import fools.datagen.commands as datagen_commands
import fools.plotting.commands as plot_commands

app = typer.Typer(no_args_is_help=True)

app.add_typer(calc_commands.app, name="calc")
app.add_typer(plot_commands.app, name="plot")
app.add_typer(datagen_commands.app, name="gen")


if __name__ == "__main__":
    app()
