"""
Manipulating strings for output.

"""
import math
import re
import sys
import textwrap

from . import term, tools
from .exceptions import SeeError
from .features import PY3


REGEX_TYPE = type(re.compile('.'))

MAX_INDENT = 4


class SeeResult(object):
    """
    The output of the :func:`see` function.

    Acts like a tuple of strings, so you can iterate over the output::

        >>> first = see()[0]

        >>> for string in see([]):
        ...     print(string)

    """
    def __init__(self, tokens):
        self._tokens = tuple(tokens)

    def __repr__(self):
        col_width = column_width(self)
        padded = [justify_token(tok, col_width) for tok in self]

        ps1 = getattr(sys, 'ps1', None)
        if ps1:
            get_len = tools.display_len if PY3 else len
            indent = ' ' * min(get_len(ps1), MAX_INDENT)
        else:
            indent = ' ' * MAX_INDENT

        return textwrap.fill(''.join(padded), term.line_width(),
                             initial_indent=indent,
                             subsequent_indent=indent)

    def __eq__(self, other):
        return tuple(self) == tuple(other)

    def __iter__(self):
        return iter(self._tokens)

    def __len__(self):
        return len(self._tokens)

    def __getitem__(self, index):
        return self._tokens[index]

    def filter(self, pattern):
        """
        Filter the results using a pattern.

        This accepts a shell-style wildcard pattern (as used by the fnmatch_
        module)::

            >>> see([]).filter('*op*')
                .copy()    .pop()

        It also accepts a regular expression. This may be a compiled regular
        expression (from the re_ module) or a string that starts with a ``/``
        (forward slash) character::

            >>> see([]).filter('/[aeiou]{2}/')
                .clear()    .count()

        .. _fnmatch: https://docs.python.org/3/library/fnmatch.html
        .. _re: https://docs.python.org/3/library/re.html
        """
        pass

    def filter_ignoring_case(self, pattern):
        """
        Like ``filter`` but case-insensitive.

        Expects a regular expression string without the surrounding ``/``
        characters.

            >>> see().filter('^my', ignore_case=True)
                MyClass()

        """
        pass

    def exclude(self, pattern):
        """
        The opposite of ``filter``: excludes items from the result that match
        a given pattern.

        Expects a regular expression string without the surrounding ``/``
        characters.
        """
        pass


def column_width(tokens):
    """
    Return a suitable column width to display one or more strings.
    """
    pass


def justify_token(tok, col_width):
    """
    Justify a string to fill one or more columns.
    """
    pass


def display_name(name, obj, local):
    """
    Get the display name of an object.

    Keyword arguments (all required):

    * ``name`` -- the name of the object as a string.
    * ``obj`` -- the object itself.
    * ``local`` -- a boolean value indicating whether the object is in local
      scope or owned by an object.

    """
    prefix = '' if local else '.'

    if isinstance(obj, SeeError):
        suffix = '?'
    elif hasattr(obj, '__call__'):
        suffix = '()'
    else:
        suffix = ''

    return ''.join((prefix, name, suffix))
