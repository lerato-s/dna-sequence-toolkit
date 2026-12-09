class DNASequence:

    def __init__(self, sequence):
        self.sequence = self.normalise(sequence) #normalise before storing
        if not self.validate(): #validate after normalising
            raise ValueError("Invalid DNA sequence.")

    #normalise : remove whitespace and turn to upper case
    def normalise(self, sequence):
        return "".join(sequence.split()).upper()

    #check if nucleotides are correct; true or flse
    def validate(self):
        if not self.sequence: #empty string
            return False
        valid_bases = {"A", "T", "C", "G"}
        for base in self.sequence:
            if base not in valid_bases:
                return False
        return True
    
    #returns number of nucleotides
    def length(self):
        return len(self.sequence)
    
    
    def complement(self):
        comp = {
            "A" : "T",
            "T" : "A",
            "G" : "C",
            "C" : "G"
        }

        comp_seq = []

        for base in self.sequence:
            comp_seq.append(comp[base])

        return "".join(comp_seq)
    

    def reverse_complement(self):
        comp = self.complement()
        rev = comp[::-1]
        return rev


    def gc_count(self):
        count = 0

        for base in self.sequence:
            if base == "G" or base == "C":
                count = count + 1
        
        return count
    

    def gc_content(self):
        total = self.length()
        gc = self.gc_count()
        gc_per = (gc / total) * 100
        return gc_per
    
    def transcribe(self):
        trans_seq = []
        for base in self.sequence:
            if base == "T":
                base = "U"
            trans_seq.append(base)
        
        return "".join(trans_seq)
        

    

    

        