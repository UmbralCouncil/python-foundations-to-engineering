# Reference environment explanation

The terminal displays text and conveys keyboard input. The shell receives
commands such as `python3 --version`, `pwd` and `nano delivery.py`. The editor
changes and saves the source file. The Python interpreter reads the saved
script when the shell launches `python3 delivery.py`; at the `>>>` prompt, it
also evaluates Python statements such as `print("Ready")` interactively.

I use `pwd` in the shell to confirm my directory, save `delivery.py` in the
editor, return to the shell, and run `python3 delivery.py`. Entering the shell
command at `>>>` or typing an unsaved editor buffer into the shell would use
the wrong tool. A successful run depends on the saved file and the chosen path.
