from Bio.Seq import Seq

dna_seq = Seq("ATGCTAGCTAGCTAGCTG")
print("Original DNA sequence:", dna_seq)

sliced_seq = dna_seq[3:11]
print("Sliced sequence (3-10):", sliced_seq)

another_seq = Seq("GGCTAG")
concatenated_seq = sliced_seq + another_seq
print("Concatenated sequence:", concatenated_seq)

trim_len = len(concatenated_seq) - (len(concatenated_seq) % 3)
trimmed_seq = concatenated_seq[:trim_len]
print("Trimmed sequence for translation:", trimmed_seq)

rna_seq = trimmed_seq.transcribe()
print("RNA sequence:", rna_seq)

protein_seq = rna_seq.translate()
print("Protein sequence:", protein_seq)