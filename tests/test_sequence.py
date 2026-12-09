
from dna_toolkit.sequence import DNASequence


def test_normalisation():
    dna = DNASequence("  atg cga  ")
    assert dna.sequence == "ATGCGA"


def test_valid_sequence():
    dna = DNASequence("ATGC")
    assert dna.validate() is True


def test_invalid_sequence():
    try:
        DNASequence("ATGX")
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_empty_sequence():
    try:
        DNASequence("   ")
        assert False, "Expected ValueError"
    except ValueError:
        pass


def test_length():
    dna = DNASequence("ATGC")
    assert dna.length() == 4
    

def test_lowercase_sequence():
    dna = DNASequence("atgc")
    assert dna.sequence == "ATGC"
