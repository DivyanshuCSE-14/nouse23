"""String and text utilities."""

from .alphabet import is_isogram, is_pangram
from .brackets import is_balanced_brackets
from .caesar import caesar_shift
from .case import to_camel_case, to_kebab_case, to_pascal_case, to_snake_case
from .checks import is_anagram, is_palindrome
from .distance import levenshtein_distance
from .frequency import char_frequency, word_frequency
from .hamming import hamming_distance
from .kmp import kmp_search
from .mask import mask_string
from .normalize import collapse_whitespace
from .rle import rle_decode, rle_encode
from .rot13 import rot13
from .similarity import jaccard_similarity
from .slugify import slugify
from .soundex import soundex
from .template import render_template
from .truncate import truncate
from .wrap import indent_text, wrap_text

__all__ = [
    "caesar_shift",
    "char_frequency",
    "collapse_whitespace",
    "hamming_distance",
    "indent_text",
    "is_anagram",
    "is_balanced_brackets",
    "is_isogram",
    "is_palindrome",
    "is_pangram",
    "jaccard_similarity",
    "kmp_search",
    "levenshtein_distance",
    "mask_string",
    "render_template",
    "rle_decode",
    "rle_encode",
    "rot13",
    "slugify",
    "soundex",
    "to_camel_case",
    "to_kebab_case",
    "to_pascal_case",
    "to_snake_case",
    "truncate",
    "word_frequency",
    "wrap_text",
]
