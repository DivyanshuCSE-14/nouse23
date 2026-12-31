"""String and text utilities."""

from .caesar import caesar_shift
from .case import to_camel_case, to_kebab_case, to_pascal_case, to_snake_case
from .checks import is_anagram, is_palindrome
from .distance import levenshtein_distance
from .frequency import char_frequency, word_frequency
from .kmp import kmp_search
from .mask import mask_string
from .normalize import collapse_whitespace
from .rle import rle_decode, rle_encode
from .slugify import slugify
from .template import render_template
from .truncate import truncate

__all__ = [
    "caesar_shift",
    "char_frequency",
    "collapse_whitespace",
    "is_anagram",
    "is_palindrome",
    "kmp_search",
    "levenshtein_distance",
    "mask_string",
    "render_template",
    "rle_decode",
    "rle_encode",
    "slugify",
    "to_camel_case",
    "to_kebab_case",
    "to_pascal_case",
    "to_snake_case",
    "truncate",
    "word_frequency",
]
