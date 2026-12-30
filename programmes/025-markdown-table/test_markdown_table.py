from markdown_table import *

def test_main():
    assert '| a |' in md_table(['a'],[[1]])
