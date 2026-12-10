# Reference prediction and observation

Before running `delivery.py`, I predicted two lines: `Mina`, then `Leave the
package at reception`. I saved the file and ran `python3 delivery.py` from the
assessment directory. The observed lines matched. The quotes in the source
were not printed; each print call ended its line.

Before running `delivery-revised.py`, I predicted `Mina`, then `Ask reception
to sign for the package`. I saved and ran it from the same directory. The
observed lines matched. Only the second instruction changed; the first print
call still uses the same string. A different fictional name or instruction can
be equally correct when its prediction matches the saved source and result.
