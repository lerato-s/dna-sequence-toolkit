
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


def test_complement():
    dna = DNASequence("ATGC")
    assert dna.complement() == "TACG"


def test_reverse_complement():
    dna1 = DNASequence("ATGC")
    assert dna1.reverse_complement() == "GCAT"
    dna2 = DNASequence("AAGTC")
    assert dna2.reverse_complement() == "GACTT"
    dna3 = DNASequence("GGCCAA")
    assert dna3.reverse_complement() == "TTGGCC"


def test_gc_content():
    dna1 = DNASequence("ATGC")
    assert dna1.gc_count() == 2
    assert dna1.gc_content() == 50.0

    dna2 = DNASequence("AAAA")
    assert dna2.gc_count() == 0
    assert dna2.gc_content() == 0

    dna3 = DNASequence("GGCC")
    assert dna3.gc_count() == 4
    assert dna3.gc_content() == 100.0


def test_gc_content_decimal():
    dna = DNASequence("AAGTC")
    assert dna.gc_content() == 40.0


def test_transcription():
    dna1 = DNASequence("ATGC")
    assert dna1.transcribe() == "AUGC"

    dna2 = DNASequence("AAAA")
    assert dna2.transcribe() == "AAAA"

    dna3 = DNASequence("TTTT")
    assert dna3.transcribe() == "UUUU"

    dna4 = DNASequence("GGCC")
    assert dna4.transcribe() == "GGCC"

    dna5 = DNASequence("AAGTC")
    assert dna5.transcribe() == "AAGUC"


def test_transcription_preserves_original():
    dna = DNASequence("ATGC")
    dna.transcribe()
    assert dna.sequence == "ATGC"

